"""
Clausewitz Engine Arabic Shaping, Visual BiDi & Smart Line-Wrap Engine
======================================================================
Converts logical Arabic strings into Clausewitz-compatible visual strings:
  - Shapes Arabic glyphs into Presentation Forms-B via arabic-reshaper
  - Reverses visual order for HOI4's LTR renderer while keeping Latin/digit runs intact
  - Preserves dynamic game tokens: [Scope.GetName], $VAR$, £icon, §X..§! color spans
  - Pre-wraps long description keys (_desc, .d) top-to-bottom while balancing § color tags

Usage:
  python tools/arabic_tool.py test "الاستقرار الوطني +10% §G[ROOT.GetName]§!"
"""
import argparse
import glob
import os
import re
import sys

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

import arabic_reshaper

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DEFAULT_MOD_DIR = os.environ.get("HOI4_MOD_DIR", os.path.join(REPO_ROOT, "mod"))

R = arabic_reshaper.ArabicReshaper(configuration={"support_ligatures": True, "delete_harakat": True})
LAT = re.compile(r"[A-Za-z0-9][A-Za-z0-9\-\./%+:,]*[A-Za-z0-9%]|[A-Za-z0-9]")
SWAP = str.maketrans("()<>{}", ")(><}{")
TOKEN = re.compile(r"(\[[^\]]*\]|\$[A-Za-z0-9_\.\|@\-]+\$|£[A-Za-z0-9_]+|§[A-Za-z0-9!]|#[A-Za-z!]+ |\\n)")
AR_LOGICAL = re.compile(r"[\u0621-\u064A]")
AR_SHAPED = re.compile(r"[\uFE70-\uFEFF]")


def visual_text(s, rtl_line=False):
    if not rtl_line and not re.search(r"[\u0600-\u06FF]", s):
        return s  # pure non-Arabic line: keep as is
    sh = R.reshape(s)[::-1].translate(SWAP)
    return LAT.sub(lambda m: m.group(0)[::-1], sh)


def units(s):
    """Split text into atomic units: ('t', text), ('k', token), ('c', color_code, [units])."""
    parts = [p for p in TOKEN.split(s) if p != ""]

    def parse(i, in_color):
        out = []
        while i < len(parts):
            p = parts[i]
            if p == "§!":
                if in_color:
                    return out, i + 1
                out.append(("k", p))
                i += 1
            elif p.startswith("§") and len(p) == 2:
                inner, i = parse(i + 1, True)
                out.append(("c", p, inner))
            elif TOKEN.fullmatch(p):
                out.append(("k", p))
                i += 1
            else:
                out.append(("t", p))
                i += 1
        return out, i

    return parse(0, False)[0]


def render(us, rtl_line=False):
    res = []
    for u in reversed(us):
        if u[0] == "t":
            res.append(visual_text(u[1], rtl_line=rtl_line))
        elif u[0] == "k":
            res.append(u[1])
        else:
            res.append(u[1] + render(u[2], rtl_line=rtl_line) + "§!")
    return "".join(res)


def wrap_logical_colored(text, width=44):
    """Wrap logical Arabic paragraphs top-to-bottom while preserving §X..§! across \\n."""
    paragraphs = text.split("\\n")
    out_paras = []
    active_color = None
    for para in paragraphs:
        if not para.strip() or len(para) <= width or not AR_LOGICAL.search(para):
            for tok in re.findall(r"§[A-Za-z0-9!]", para):
                active_color = None if tok == "§!" else tok
            out_paras.append(para)
            continue
        words = para.split(" ")
        lines = []
        cur = []
        cur_vis_len = 0
        for w in words:
            vis = re.sub(r"§[A-Za-z0-9!]|\[[^\]]*\]|\$[^$]+\$|£[A-Za-z0-9_]+", "", w)
            wlen = len(vis) if vis else min(len(w), 8)
            if cur and cur_vis_len + 1 + wlen > width:
                line_str = " ".join(cur)
                if active_color and line_str.count("§!") < line_str.count(active_color):
                    line_str += "§!"
                lines.append(line_str)
                cur = [active_color + w if (active_color and not w.startswith("§")) else w]
                cur_vis_len = wlen
            else:
                cur.append((active_color + w) if (not cur and active_color and not w.startswith("§")) else w)
                cur_vis_len += (1 if cur_vis_len else 0) + wlen
            for tok in re.findall(r"§[A-Za-z0-9!]", w):
                active_color = None if tok == "§!" else tok
        if cur:
            lines.append(" ".join(cur))
        out_paras.append("\\n".join(lines))
    return "\\n".join(out_paras)


def convert(s, key="", wrap_width=44):
    """Convert logical Arabic text into Clausewitz-ready shaped & BiDi-ordered text."""
    if AR_SHAPED.search(s):
        return s
    if (key.endswith("_desc") or key.endswith(".d")) and len(s) > 65 and AR_LOGICAL.search(s):
        s = wrap_logical_colored(s, width=wrap_width)
    lines = s.split("\\n")
    out_lines = []
    for line in lines:
        rtl = bool(re.search(r"[\u0600-\u06FF]", line))
        out_lines.append(render(units(line), rtl_line=rtl))
    return "\\n".join(out_lines)


def apply_tsv_batches(batches_dir, mod_dir):
    """Apply logical Arabic TSV batches (key<TAB>text) into zz_arabic_plus_l_english.yml."""
    entries = {}
    for p in sorted(glob.glob(os.path.join(batches_dir, "*.tsv"))):
        with open(p, encoding="utf-8-sig") as fh:
            for line in fh:
                line = line.rstrip("\r\n")
                if not line or "\t" not in line:
                    continue
                k, v = line.split("\t", 1)
                entries[k.strip()] = v

    out_yml = os.path.join(mod_dir, "localisation", "english", "replace", "zz_arabic_plus_l_english.yml")
    os.makedirs(os.path.dirname(out_yml), exist_ok=True)
    with open(out_yml, "w", encoding="utf-8-sig", newline="\n") as fh:
        fh.write("l_english:\n")
        for k, v in entries.items():
            clean_v = v.replace('\\"', '"')
            shaped = convert(clean_v, key=k).replace('\\"', '"').replace('"', '\\"')
            fh.write(f' {k}: "{shaped}"\n')
    print(f"Wrote {len(entries):,} shaped keys -> {out_yml}")


def main():
    parser = argparse.ArgumentParser(description="Clausewitz Arabic shaping & BiDi conversion tool.")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_test = sub.add_parser("test", help="Preview shaped Clausewitz output for a logical Arabic string")
    p_test.add_argument("text", help="Logical Arabic string")
    p_test.add_argument("--key", default="_desc", help="Optional key suffix (e.g. _desc to enable wrapping)")

    p_apply = sub.add_parser("apply", help="Apply logical Arabic TSV batches to mod localization")
    p_apply.add_argument("--batches-dir", required=True, help="Directory containing *.tsv translation batches")
    p_apply.add_argument("--mod-dir", default=DEFAULT_MOD_DIR, help="Target mod directory (default: ./mod)")

    args = parser.parse_args()
    if args.cmd == "test":
        print(convert(args.text, key=args.key))
    elif args.cmd == "apply":
        apply_tsv_batches(args.batches_dir, args.mod_dir)


if __name__ == "__main__":
    main()
