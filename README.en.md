# 🌍 Millennium Dawn Arabic Plus | تعريب العصر الحديث الكامل

> **Complete 100% Arabic Localization & Clausewitz BiDi Engineering Pipeline for *Hearts of Iron IV: Millennium Dawn* — Multiplayer Checksum Safe.**

<p align="center">
  <a href="README.md"><b>🇸🇦 العودة للتوثيق الرئيسي بالعربية (README.md)</b></a>
</p>

[![Steam Workshop](https://img.shields.io/badge/Steam_Workshop-Subscribe_Now-1b2838?style=for-the-badge&logo=steam)](https://steamcommunity.com/sharedfiles/filedetails/?id=3818475655)
[![Version](https://img.shields.io/badge/Version-v1.19.2-10b981?style=for-the-badge)](../../releases/latest)
[![HOI4 Compatibility](https://img.shields.io/badge/HOI4-1.19.*-2563eb?style=for-the-badge)](#)
[![Millennium Dawn](https://img.shields.io/badge/Millennium_Dawn-v2.0.3-f59e0b?style=for-the-badge)](#)
[![Checksum Safe](https://img.shields.io/badge/Multiplayer-Checksum_Safe_100%25-16a34a?style=for-the-badge)](#)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge)](LICENSE)

---

## 📊 Project Scale & Highlights

Paradox's **Clausewitz Engine** does not natively support Arabic glyph shaping or Right-to-Left (RTL) paragraph wrapping. **Millennium Dawn Arabic Plus** combines a **100% translated localization corpus** with a custom **Python BiDi, glyph-shaping, smart line-wrapping, and QA auditing pipeline**:

| Metric | Value |
| :--- | :--- |
| **Steam Workshop Page** | [steamcommunity.com/sharedfiles/filedetails/?id=3818475655](https://steamcommunity.com/sharedfiles/filedetails/?id=3818475655) |
| **Total Translated Lines** | **370,600+** lines across **475** localization YAML files |
| **Unique Localization Keys** | **342,864** total keys (**317,228** Arabic keys — 100% coverage for Millennium Dawn `v2.0.3` + HOI4 `1.19.*`) |
| **Smart Line-Wrapping** | **67,000+** multi-line descriptions pre-wrapped top-to-bottom (fixes Clausewitz bottom-to-top RTL reading bug) |
| **Color & Variable Integrity** | **8,981** leaked `§` color spans fixed & balanced; dynamic `$VAR$`, `[Scope.GetName]`, and `£icon` tokens preserved |
| **Multiplayer Checksum** | **100% Safe** (modifies `localisation/`, `interface/`, and `gfx/` only — zero gameplay/history/script overrides) |

---

## 🚀 Installation (For Players)

### Option 1: Steam Workshop *(Recommended — Auto-Updates)*
1. Subscribe on Steam Workshop: **[Millennium Dawn Arabic Plus (ID: 3818475655)](https://steamcommunity.com/sharedfiles/filedetails/?id=3818475655)**
2. Open **Paradox Launcher** and add both mods to your Playset:
   - `Millennium Dawn: A Modern Day Mod`
   - `Millennium Dawn Arabic Plus | تعريب العصر الحديث الكامل`
3. Launch *Hearts of Iron IV* and enjoy full Arabic localization!

### Option 2: Manual Download *(Non-Steam / Offline via GitHub Releases)*
> **Note:** Compiled bitmap Arabic font atlases (`gfx/fonts/*.dds`, ~328 MB raw) are excluded from Git history to keep the repository lightweight and fast to clone, and are bundled inside the ready-to-play release archive.

1. Download **`Millennium_Dawn_Arabic_Plus_by_senpaiksa22.zip`** from the **[GitHub Releases](../../releases/latest)** tab.
2. Extract the archive — you will get `md_arabic_plus/` and `md_arabic_plus.mod`.
3. Copy both into your HOI4 mod folder:
   ```text
   Documents\Paradox Interactive\Hearts of Iron IV\mod\
   ```
4. Enable both `Millennium Dawn` and `Millennium Dawn Arabic Plus` in Paradox Launcher.

---

## 🛠️ Open-Source Localization & QA Tools (`tools/`)

This repository ships the Python engineering tools used to maintain, audit, and update the localization across major *Millennium Dawn* releases:

### 1. Quality Audit, Checksum Safety & Upstream Diff Checker (`tools/check_md_update.py`)
Validates all 475 YAML files for UTF-8 BOM compliance, YAML syntax, broken `$VAR$` or `[Tag]` line breaks, reversed `$FMT|VAR$` tokens, leaked `§` color tags, and `.gui`/`.gfx` BOM safety — and can diff against an upstream Millennium Dawn update to export any newly added keys to JSON.

```bash
# Run full technical health & checksum audit on ./mod
python tools/check_md_update.py

# Compare against upstream Millennium Dawn workshop folder & export new keys
python tools/check_md_update.py --md-dir "<path-to-steam-workshop-2777392649>" --export-diff
```

### 2. Clausewitz Arabic Shaping & BiDi Engine (`tools/arabic_tool.py`)
Shapes logical Arabic into Presentation Forms-B, reverses visual order for Clausewitz's LTR renderer while preserving Latin/numeric runs and game tokens (`[ROOT.GetName]`, `$VAL$`, `£icon`, `§G...§!`), and pre-wraps long descriptions top-to-bottom.

```bash
pip install -r requirements.txt

# Preview Clausewitz-ready visual output for any Arabic string
python tools/arabic_tool.py test "الاستقرار الوطني +10% §G[ROOT.GetName]§!"
```

---

## 📁 Repository Structure

```text
millennium-dawn-arabic/
├── mod/
│   ├── descriptor.mod          # Official v1.19.2 mod metadata (Steam ID 3818475655)
│   ├── thumbnail.png           # Official Steam Workshop artwork
│   ├── interface/              # Arabic UI alignment & font definitions (.gui / .gfx)
│   └── localisation/           # 475 UTF-8-BOM YAML localization files (SHA-256 synced with Steam)
├── tools/
│   ├── check_md_update.py      # Automated localization QA, checksum safety & upstream MD diff tool
│   └── arabic_tool.py          # Arabic glyph shaping, BiDi reversal & smart line-wrapping engine
├── requirements.txt            # Python dependencies (arabic-reshaper)
├── README.md                   # Primary Arabic documentation
├── README.en.md                # Full English documentation
└── LICENSE                     # MIT License
```

---

## 🤝 Credits & Contributing

- **Lead Maintainer & Developer:** **Marwan (`senpaiksa22`)** — [All Links](https://linktr.ee/senpai_ksa22)
- **Foundational Credit:** Originally built upon the early discontinued Arabic translation base by **Hibiki**, then completely rebuilt, expanded to 100% coverage, engineered for BiDi/line-wrapping, and updated for HOI4 `1.19.*` & Millennium Dawn `v2.0.3`.
- Pull requests, translation refinements, and bug reports are always welcome via **GitHub Issues** & **Pull Requests**!

---

## 📄 License

The localization tooling and custom localization work in this repository are released under the **[MIT License](LICENSE)**.  
*Hearts of Iron IV* is a trademark of Paradox Interactive AB; *Millennium Dawn* belongs to its respective mod team.
