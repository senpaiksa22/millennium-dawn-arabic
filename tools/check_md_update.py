"""
Millennium Dawn Arabic Plus — Quality Audit & Upstream Update Diff Tool
=======================================================================
Audits HOI4 Arabic localization files for:
  - Checksum / Multiplayer safety (no common/history/events/map/decisions)
  - UTF-8 BOM compliance (.yml MUST have BOM; .gui/.gfx MUST NOT have BOM)
  - Localization YAML syntax, balanced brackets, valid § color tags, intact $VAR$ tokens
  - Optional upstream comparison against Millennium Dawn (missing/new keys & variable parity)

Usage:
  python tools/check_md_update.py
  python tools/check_md_update.py --mod-dir mod --md-dir "<path-to-steam-md-2777392649>"
  python tools/check_md_update.py --md-dir "<path-to-steam-md-2777392649>" --export-diff
"""
import os
import re
import sys
import json
import argparse
from collections import Counter, defaultdict

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DEFAULT_MOD_ROOT = os.environ.get("HOI4_MOD_DIR", os.path.join(REPO_ROOT, "mod"))
DEFAULT_MD_ROOT = os.environ.get("MD_WORKSHOP_DIR", "")

KEY_RE = re.compile(r'^\s*([A-Za-z0-9_.\-]+):(\d*)\s*"(.*)"\s*(?:#.*)?$')
VAR_RE = re.compile(r'\[[^\]]+\]|\$[A-Za-z0-9_.\-|%+0-9=]+\$')
DOLLAR_PIPE_RE = re.compile(r'\$([^$\s"]+)\|([^$\s"]+)\$')
AR_RE = re.compile(r'[\u0600-\u06FF\uFB50-\uFDFF\uFE70-\uFEFF]')
BROKEN_DOLLAR_NL = re.compile(r'\$[A-Za-z0-9_.\-]*[A-Za-z_][A-Za-z0-9_.\-]*\\n[A-Za-z0-9_.\-]*[A-Za-z_][A-Za-z0-9_.\-]*\$')
BROKEN_BRACKET_NL = re.compile(r'\[[^\]]*\\n[^\]]*\]')
BROKEN_SEC = re.compile(r'§(?![A-Za-z0-9!])')

CHECKSUM_RISK_DIRS = {"common", "history", "events", "map", "decisions"}


def read_descriptor(root):
    p = os.path.join(root, "descriptor.mod")
    info = {}
    if os.path.exists(p):
        txt = open(p, "r", encoding="utf-8", errors="replace").read()
        for field in ("version", "supported_version", "remote_file_id"):
            m = re.search(rf'^\s*{field}\s*=\s*"([^"]+)"', txt, re.M)
            if m:
                info[field] = m.group(1)
    return info


def load_loc_tree(base_dir):
    """Load keys in HOI4 load order (main alphabetically, then replace/ alphabetically)."""
    files_ordered = []
    for root, _, files in os.walk(base_dir):
        for f in sorted(files):
            if not f.endswith(".yml"):
                continue
            full = os.path.join(root, f)
            rel = os.path.relpath(full, base_dir)
            is_rep = rel.startswith("replace" + os.sep) or rel.startswith("replace/")
            files_ordered.append((1 if is_rep else 0, rel, full))
    files_ordered.sort()

    effective = {}
    key_file = {}
    for _, rel, full in files_ordered:
        with open(full, "r", encoding="utf-8-sig", errors="replace") as fh:
            for line in fh:
                m = KEY_RE.match(line.rstrip("\r\n"))
                if m:
                    effective[m.group(1)] = m.group(3)
                    key_file[m.group(1)] = rel
    return effective, key_file, files_ordered


def main():
    parser = argparse.ArgumentParser(description="Audit Millennium Dawn Arabic Plus & detect upstream MD updates.")
    parser.add_argument("--mod-dir", default=DEFAULT_MOD_ROOT, help="Path to Arabic mod directory (default: ./mod)")
    parser.add_argument("--md-dir", default=DEFAULT_MD_ROOT, help="Optional path to upstream Millennium Dawn workshop folder (ID 2777392649)")
    parser.add_argument("--export-diff", action="store_true", help="Export missing/new upstream MD keys to JSON")
    args = parser.parse_args()

    mod_root = os.path.abspath(args.mod_dir)
    mod_loc = os.path.join(mod_root, "localisation", "english")

    print("=" * 68)
    print("  Millennium Dawn Arabic Plus — Audit & Update Checker")
    print("=" * 68)

    # 1. Versions & Checksum safety
    mod_desc = read_descriptor(mod_root)
    print(f"[Versions] MOD: v{mod_desc.get('version','?')} (HOI4 {mod_desc.get('supported_version','?')}) | Workshop ID: {mod_desc.get('remote_file_id','?')}")

    top_dirs = [d for d in sorted(os.listdir(mod_root)) if os.path.isdir(os.path.join(mod_root, d))]
    risk_dirs = [d for d in top_dirs if d.lower() in CHECKSUM_RISK_DIRS]
    print(f"[Checksum] Top dirs: {top_dirs} | Risk dirs: {risk_dirs} -> {'SAFE' if not risk_dirs else 'WARNING!'}")

    # Check interface/.gui BOM
    gui_bom = []
    iface_dir = os.path.join(mod_root, "interface")
    if os.path.isdir(iface_dir):
        for f in os.listdir(iface_dir):
            if f.endswith((".gui", ".gfx")):
                if open(os.path.join(iface_dir, f), "rb").read(3) == b"\xef\xbb\xbf":
                    gui_bom.append(f)
    print(f"[Interface] .gui/.gfx with BOM (must be empty): {gui_bom}")

    # 2. Scan MOD technical health
    mod_eff, mod_file, mod_files = load_loc_tree(mod_loc)
    missing_bom = 0
    dup_headers = 0
    syntax_errors = 0
    broken_bracket_nl = 0
    broken_dollar_nl = 0
    broken_sec_tags = 0
    unclosed_brackets = 0
    rev_dollar_pipes = 0

    for _, rel, full in mod_files:
        raw_bytes = open(full, "rb").read()
        if not raw_bytes.startswith(b"\xef\xbb\xbf"):
            missing_bom += 1
        lines = raw_bytes.decode("utf-8-sig", errors="replace").splitlines()
        headers = sum(1 for l in lines if l.strip() == "l_english:")
        if headers != 1:
            dup_headers += 1
        for line in lines:
            s = line.strip()
            if not s or s.startswith("#") or s == "l_english:":
                continue
            m = KEY_RE.match(line)
            if not m:
                syntax_errors += 1
                continue
            val = m.group(3)
            if BROKEN_BRACKET_NL.search(val):
                broken_bracket_nl += 1
            if BROKEN_DOLLAR_NL.search(val):
                broken_dollar_nl += 1
            if BROKEN_SEC.search(val):
                broken_sec_tags += 1
            if val.count("[") != val.count("]"):
                unclosed_brackets += 1
            for dm in DOLLAR_PIPE_RE.finditer(val):
                left, right = dm.group(1), dm.group(2)
                if not left[0].isalpha() and right[0].isalpha():
                    rev_dollar_pipes += 1

    ar_keys = sum(1 for v in mod_eff.values() if AR_RE.search(v))
    print("\n[Technical Health]")
    print(f"  YML files          : {len(mod_files)}")
    print(f"  Total unique keys  : {len(mod_eff):,} (Arabic: {ar_keys:,})")
    print(f"  Missing UTF-8 BOM  : {missing_bom}")
    print(f"  Bad/Dup headers    : {dup_headers}")
    print(f"  Syntax errors      : {syntax_errors}")
    print(f"  Broken [...\\n...]  : {broken_bracket_nl}")
    print(f"  Broken $...\\n...$  : {broken_dollar_nl}")
    print(f"  Reversed $FMT|VAR$ : {rev_dollar_pipes}")
    print(f"  Broken § tags      : {broken_sec_tags}")
    print(f"  Unclosed brackets  : {unclosed_brackets}")

    # 3. Optional upstream Millennium Dawn diff comparison
    total_missing = 0
    if args.md_dir and os.path.isdir(os.path.join(args.md_dir, "localisation", "english")):
        md_root = os.path.abspath(args.md_dir)
        md_desc = read_descriptor(md_root)
        print(f"\n[Upstream MD] v{md_desc.get('version','?')} (HOI4 {md_desc.get('supported_version','?')}) | ID: {md_desc.get('remote_file_id','?')}")

        orig_eff, orig_file, _ = load_loc_tree(os.path.join(md_root, "localisation", "english"))
        missing_keys = defaultdict(dict)
        var_mismatches = 0
        for k, oval in orig_eff.items():
            if k not in mod_eff:
                missing_keys[orig_file[k]][k] = oval
            else:
                if Counter(VAR_RE.findall(oval)) != Counter(VAR_RE.findall(mod_eff[k])):
                    var_mismatches += 1

        total_missing = sum(len(v) for v in missing_keys.values())
        print(f"  Upstream MD unique keys : {len(orig_eff):,}")
        print(f"  Missing MD keys in MOD  : {total_missing:,}")
        print(f"  Var mismatches vs MD    : {var_mismatches:,}")

        if args.export_diff:
            out_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "md_new_keys_to_translate.json")
            with open(out_path, "w", encoding="utf-8") as fh:
                json.dump(missing_keys, fh, ensure_ascii=False, indent=2)
            print(f"\n[Export] Wrote {total_missing} missing/new MD keys to:\n  {out_path}")
    else:
        print("\n[Upstream MD] Skipped (pass --md-dir <path-to-MD-2777392649> to compare against upstream Millennium Dawn).")

    all_clean = (
        not risk_dirs and not gui_bom and missing_bom == 0 and dup_headers == 0
        and syntax_errors == 0 and broken_bracket_nl == 0 and broken_dollar_nl == 0
        and rev_dollar_pipes == 0 and broken_sec_tags == 0 and unclosed_brackets == 0
        and total_missing == 0
    )
    print("\n" + "=" * 68)
    print("  OVERALL STATUS:", "ALL GREEN - RELEASE READY!" if all_clean else "ISSUES DETECTED - CHECK ABOVE")
    print("=" * 68)
    sys.exit(0 if all_clean else 1)


if __name__ == "__main__":
    main()
