# 🌍 تعريب العصر الحديث الكامل | Millennium Dawn Arabic Plus

> **التعريب الشامل بنسبة 100% وأدوات هندسة التعريب العربي لمود *Millennium Dawn* في لعبة *Hearts of Iron IV* — متوافق 100% مع اللعب الجماعي (Checksum Safe).**

<p align="center">
  <a href="README.md"><b>🇬🇧 Read in English (README.md)</b></a>
</p>

[![Steam Workshop](https://img.shields.io/badge/Steam_Workshop-اشترك_في_الوركشوب-1b2838?style=for-the-badge&logo=steam)](https://steamcommunity.com/sharedfiles/filedetails/?id=3818475655)
[![Version](https://img.shields.io/badge/الإصدار-v1.19.2-10b981?style=for-the-badge)](../../releases/latest)
[![Checksum Safe](https://img.shields.io/badge/الأونلاين-Checksum_Safe_100%25-16a34a?style=for-the-badge)](#)

---

## 📊 إحصائيات ومميزات المشروع (`v1.19.2`)

- 🔗 **صفحة Steam Workshop الرسمية:** [steamcommunity.com/sharedfiles/filedetails/?id=3818475655](https://steamcommunity.com/sharedfiles/filedetails/?id=3818475655)
- 📝 **تغطية 100% بدون نقص:** **342,864** مفتاحاً فريداً (**317,228** مفتاحاً معرّباً بالكامل، وأكثر من **370,600** سطر) عبر **475 ملفاً** متوافقة مع **HOI4 `1.19.*`** و **Millennium Dawn `v2.0.3`**.
- 📖 **حل انقلاب الأسطر (Smart Line-Wrapping):** إعادة تغليف وترتيب أكثر من **67,000 وصف وتلميح** (التركيزات، الأحداث، القرارات، الاقتصاد، الطاقة) لتُقرأ من الأعلى إلى الأسفل بشكل طبيعي داخل محرك Clausewitz.
- 🎨 **إصلاح الألوان والمتغيرات البرمجية:** إغلاق وتصحيح **8,981** وسم لون (`§`) منعاً لتسريب الألوان، ومزامنة كاملة لمتغيرات `$VAR$` و `[Scope.GetName]` و `£icon` (الطاقة، الميزانية، الأحزاب، النفوذ، الأقمار الصناعية، والسلام المشروط).
- 🛡️ **آمن 100% للأونلاين (Checksum Safe):** يحتوي فقط على مجلدات `localisation/` و `interface/` و `gfx/` دون أي مساس بملفات القواعد أو التاريخ.

---

## 🚀 طريقة التثبيت للاعبين

### الطريقة 1: عبر Steam Workshop *(الأسهل — تحديثات تلقائية)*
1. افتح صفحة المود واشترك فيها: **[Millennium Dawn Arabic Plus](https://steamcommunity.com/sharedfiles/filedetails/?id=3818475655)**
2. افتح **Paradox Launcher** وفعّل المودين معاً في نفس الـ Playset:
   - `Millennium Dawn: A Modern Day Mod`
   - `Millennium Dawn Arabic Plus | تعريب العصر الحديث الكامل`

### الطريقة 2: التثبيت اليدوي *(خارج ستيم عبر GitHub Releases)*
> *(ملاحظة: ملفات الخطوط النقطية `gfx/fonts/*.dds` بحجم ~328 MB خام تم استبعادها من سجل Git لتسريع المستودع، وهي مدمجة بالكامل داخل الحزمة الجاهزة في صفحة Releases).*

1. حمّل ملف **`Millennium_Dawn_Arabic_Plus_by_senpaiksa22.zip`** من تبويب **[Releases](../../releases/latest)**.
2. فك الضغط لتحصل على المجلد `md_arabic_plus` والملف `md_arabic_plus.mod`.
3. انسخهما معاً إلى مسار مودات اللعبة:
   ```text
   Documents\Paradox Interactive\Hearts of Iron IV\mod\
   ```
4. فعّل المود بجانب المود الأصلي من لانشر اللعبة واستمتع!

---

## 🛠️ أدوات بايثون مفتوحة المصدر (`tools/`)

يضم المستودع أدوات التعريب والفحص الآلي مفتوحة المصدر:
- **[`tools/check_md_update.py`](tools/check_md_update.py):** فحص صحة جميع ملفات الـ 475 (BOM، الـ Syntax، توازن الأقواس، سلامة الشكيم، ومقارنة التحديثات الجديدة من مود Millennium Dawn وتصدير المفاتيح الناقصة إلى JSON).
- **[`tools/arabic_tool.py`](tools/arabic_tool.py):** محرك تشكيل الحروف العربية (Presentation Forms-B) وعكسها لمحرك Clausewitz مع الحفاظ على المتغيرات والألوان وتغليف الفقرات الطويلة من الأعلى للأسفل.

```bash
# فحص سلامة جميع ملفات التعريب والشكيم
python tools/check_md_update.py

# تجربة تشكيل وتغليف أي نص عربي لمحرك Clausewitz
pip install -r requirements.txt
python tools/arabic_tool.py test "الاستقرار الوطني +10% §G[ROOT.GetName]§!"
```

---

## 🤝 الحقوق والشكر

- **التعريب والتطوير والصيانة:** **مروان (`senpaiksa22`)** — [جميع الروابط](https://linktr.ee/senpai_ksa22)
- **شكر وتقدير:** بُني المشروع في بدايته على النسخة الأولية غير المكتملة للأخ **هيبيكي (Hibiki)**، ثم أُعيد بناؤه وإكماله بنسبة 100% وتطوير أدوات التشكيل والفحص الآلي للتوافق مع أحدث إصدارات اللعبة والمود.

---

## 📄 الترخيص

متاح بموجب رخصة **[MIT License](LICENSE)**.
