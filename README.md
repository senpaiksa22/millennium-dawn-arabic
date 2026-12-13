# 🌍 تعريب العصر الحديث الكامل | Millennium Dawn Arabic Plus

> **التعريب الشامل بنسبة 100% وأدوات هندسة التعريب العربي لمود *Millennium Dawn* في لعبة *Hearts of Iron IV* — متوافق 100% مع اللعب الجماعي (Checksum Safe).**

<p align="center">
  <a href="README.en.md"><b>🇬🇧 Read Documentation in English (README.en.md)</b></a>
</p>

[![Steam Workshop](https://img.shields.io/badge/Steam_Workshop-اشترك_في_الوركشوب-1b2838?style=for-the-badge&logo=steam)](https://steamcommunity.com/sharedfiles/filedetails/?id=3818475655)
[![Version](https://img.shields.io/badge/الإصدار-v1.19.2-10b981?style=for-the-badge)](../../releases/latest)
[![HOI4 Compatibility](https://img.shields.io/badge/HOI4-1.19.*-2563eb?style=for-the-badge)](#)
[![Millennium Dawn](https://img.shields.io/badge/Millennium_Dawn-v2.0.3-f59e0b?style=for-the-badge)](#)
[![Checksum Safe](https://img.shields.io/badge/الأونلاين-Checksum_Safe_100%25-16a34a?style=for-the-badge)](#)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge)](LICENSE)

---

## 📊 إحصائيات ومميزات المشروع (`v1.19.2`)

لأن محرك **Clausewitz** في ألعاب بارادوكس لا يدعم تشكيل الحروف العربية أو اتجاه القراءة من اليمين لليسار بشكل أصلي، يجمع **تعريب العصر الحديث الكامل** بين **ترجمة شاملة بنسبة 100%** وبين **أدوات Python هندسية مخصصة** للتشكيل وعكس الأسطر والفحص الآلي:

| المعيار | التفاصيل |
| :--- | :--- |
| **صفحة Steam Workshop الرسمية** | [steamcommunity.com/sharedfiles/filedetails/?id=3818475655](https://steamcommunity.com/sharedfiles/filedetails/?id=3818475655) |
| **إجمالي مفاتيح وأسطر التعريب** | **342,864** مفتاحاً فريداً (**317,228** مفتاحاً معرّباً، وأكثر من **370,600** سطر) عبر **475 ملفاً** |
| **التوافق** | **HOI4 `1.19.*`** + **Millennium Dawn `v2.0.3`** بنسبة تغطية **100%** بدون نصوص ناقصة |
| **حل انقلاب الأسطر (Smart Line-Wrapping)** | إعادة تغليف وترتيب أكثر من **67,000** وصف وتلميح (التركيزات، الأحداث، القرارات، الاقتصاد، الطاقة) لتُقرأ من الأعلى للأسفل بشكل سليم |
| **سلامة الألوان والمتغيرات** | إصلاح وإغلاق **8,981** وسم لون (`§`) منعاً لتسريب الألوان، ومزامنة متغيرات `$VAR$` و `[Scope.GetName]` و `£icon` |
| **اللعب الجماعي (Checksum Safe)** | **آمن 100%** — يعدّل مجلدات `localisation/` و `interface/` و `gfx/` فقط دون المساس بملفات اللعب أو التاريخ |

---

## 🚀 طريقة التثبيت للاعبين

### الطريقة 1: عبر Steam Workshop *(الأسهل — تحديثات تلقائية)*
1. افتح صفحة المود واشترك فيها: **[Millennium Dawn Arabic Plus (ID: 3818475655)](https://steamcommunity.com/sharedfiles/filedetails/?id=3818475655)**
2. افتح **Paradox Launcher** وفعّل المودين معاً في نفس الـ Playset:
   - `Millennium Dawn: A Modern Day Mod`
   - `Millennium Dawn Arabic Plus | تعريب العصر الحديث الكامل`
3. شغّل اللعبة واستمتع بالتعريب الكامل!

### الطريقة 2: التثبيت اليدوي *(خارج ستيم عبر GitHub Releases)*
> **ملاحظة:** ملفات الخطوط النقطية (`gfx/fonts/*.dds` بحجم ~328 MB خام) مستبعدة من سجل Git للحفاظ على سرعة وخفة المستودع، ومرفقة بالكامل داخل الحزمة الجاهزة في صفحة Releases.

1. حمّل ملف **`Millennium_Dawn_Arabic_Plus_by_senpaiksa22.zip`** من تبويب **[Releases](../../releases/latest)**.
2. فك الضغط لتحصل على مجلد `md_arabic_plus` وملف `md_arabic_plus.mod`.
3. انسخهما معاً إلى مسار مودات اللعبة في جهازك:
   ```text
   Documents\Paradox Interactive\Hearts of Iron IV\mod\
   ```
4. فعّل المود بجانب المود الأصلي من لانشر اللعبة واستمتع!

---

## 🛠️ أدوات بايثون مفتوحة المصدر (`tools/`)

يضم المستودع أدوات التعريب والفحص الآلي المستخدمة في صيانة وتحديث المود مع كل إصدار جديد من *Millennium Dawn*:

- **[`tools/check_md_update.py`](tools/check_md_update.py):** فحص شامل لجميع ملفات الـ 475 (سلامة UTF-8 BOM، الـ Syntax، توازن الأقواس، سلامة الشكيم، ومقارنة التحديثات الجديدة من مود Millennium Dawn الأصلي وتصدير المفاتيح الجديدة إلى JSON).
- **[`tools/arabic_tool.py`](tools/arabic_tool.py):** محرك تشكيل الحروف العربية (Presentation Forms-B) وعكسها لمحرك Clausewitz مع الحفاظ على المتغيرات والألوان وتغليف الفقرات الطويلة من الأعلى إلى الأسفل.

```bash
# فحص سلامة جميع ملفات التعريب والشكيم
python tools/check_md_update.py

# تجربة تشكيل وتغليف أي نص عربي لمحرك Clausewitz
pip install -r requirements.txt
python tools/arabic_tool.py test "الاستقرار الوطني +10% §G[ROOT.GetName]§!"
```

---

## 📁 هيكل المستودع

```text
millennium-dawn-arabic/
├── mod/
│   ├── descriptor.mod          # بيانات المود الرسمية للإصدار v1.19.2 (Steam ID: 3818475655)
│   ├── thumbnail.png           # صورة الغلاف الرسمية
│   ├── interface/              # ملفات محاذاة الواجهة وتعريفات الخطوط العربية (.gui / .gfx)
│   └── localisation/           # جميع ملفات التعريب الـ 475 (مطابقة SHA-256 لنسخة ستيم)
├── tools/
│   ├── check_md_update.py      # أداة الفحص الآلي، سلامة الشكيم، ورصد تحديثات المود الأصلي
│   └── arabic_tool.py          # محرك تشكيل الحروف العربية وعكس BiDi وتغليف الفقرات
├── requirements.txt            # اعتماديات بايثون (arabic-reshaper)
├── README.md                   # التوثيق الرئيسي بالعربية
├── README.en.md                # التوثيق الكامل بالإنجليزية (English Documentation)
└── LICENSE                     # رخصة MIT
```

---

## 🤝 الحقوق والمساهمة

- **التعريب والتطوير والصيانة:** **مروان (`senpaiksa22`)** — [جميع الروابط](https://linktr.ee/senpai_ksa22)
- **شكر وتقدير:** بُني المشروع في بدايته على النسخة الأولية غير المكتملة للأخ **هيبيكي (Hibiki)**، ثم أُعيد بناؤه وإكماله بنسبة 100% وتطوير أدوات التشكيل والفحص الآلي للتوافق مع أحدث إصدارات اللعبة والمود.
- نرحّب بأي مساهمات أو اقتراحات تحسين أو بلاغات أخطاء عبر **Issues** و **Pull Requests**!

---

## 📄 الترخيص

أدوات التعريب وملفات الترجمة المخصصة في هذا المستودع متاحة بموجب رخصة **[MIT License](LICENSE)**.  
*Hearts of Iron IV* علامة تجارية لشركة Paradox Interactive AB، ومود *Millennium Dawn* يعود لفريقه المطور.
