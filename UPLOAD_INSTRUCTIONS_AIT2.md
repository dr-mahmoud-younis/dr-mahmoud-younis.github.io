# حزمة رفع مقال وريل تسمم الغدة بالأميودارون من النوع الثاني (AIT-2)

المستودع: https://github.com/dr-mahmoud-younis/dr-mahmoud-younis.github.io

## الملفات المطلوب رفعها إلى جذر المستودع

| الملف | الوصف |
| --- | --- |
| `index.html` | نسخة محدّثة: الريل أول فيديو، والمقال أول معاينة، ورابط في التذييل |
| `articles.html` | نسخة محدّثة: المقال أول قائمة المقالات |
| `sitemap.xml` | نسخة محدّثة: رابط صفحة المقال الجديدة |
| `amiodarone-induced-thyrotoxicosis-type-2-ar-en.html` | المقال الكامل بالعربية والإنجليزية مع زر تبديل اللغة، ومشغّل الريل، ودليل المشاهد التسعة، والمراجع |
| `amiodarone-thyrotoxicosis-type-2-ar.mp4` | ريل عربي عمودي 1080×1920 بالصوت المصري والترجمة المدمجة (~٣:٣٦ دقيقة) |
| `amiodarone-thyrotoxicosis-type-2-ar-poster.jpg` | غلاف الفيديو |
| `amiodarone-thyrotoxicosis-type-2-ar.vtt` | ترجمة اختيارية لمشغّل الفيديو |
| `amiodarone-thyrotoxicosis-type-2-ar.srt` / `.ass` | ملفات الترجمة المصدرية |
| `amiodarone-ait2-scene-01.png` … `09.png` | صور المشاهد التسعة المستخدمة في «دليل المشاهد» داخل المقال |
| `amiodarone-thyrotoxicosis-type-2-storyboard.md` | شرح كل مشهد: العنوان، الرسم التوضيحي، النص على الشاشة، والنص الصوتي ومدته |
| `amiodarone-thyrotoxicosis-type-2-reel-script-ar.txt` | نص الريل باللهجة المصرية |
| `scenes_data.py` + `build_reel.py` + `REEL_GENERATOR_WORKFLOW.md` | مصدر توليد الريل (اختياري، لإعادة الإنتاج أو تعديل مشهد) |

## طريقة الرفع
1. فك ضغط `AIT2-upload-bundle.zip` على جهازك؛ **لا ترفع ملف ZIP نفسه**.
2. افتح المستودع واختر **Add file → Upload files**.
3. اسحب جميع الملفات أعلاه إلى جذر المستودع بجانب `index.html`.
4. وافق على استبدال `index.html` و`articles.html` و`sitemap.xml` بالنسخ المحدّثة.
5. رسالة الالتزام المقترحة:
   `Add bilingual AIT-2 article and scene-by-scene Arabic reel`
   ثم اضغط **Commit changes**.

## التحقق بعد النشر
بعد اكتمال بناء GitHub Pages، حدّث الموقع تحديثًا قويًا (Ctrl+F5):
- الرئيسية (الريل أول فيديو): https://dr-mahmoud-younis.github.io/#v
- قائمة المقالات: https://dr-mahmoud-younis.github.io/articles.html
- المقال بالعربية والإنجليزية: https://dr-mahmoud-younis.github.io/amiodarone-induced-thyrotoxicosis-type-2-ar-en.html
- ملف الفيديو: https://dr-mahmoud-younis.github.io/amiodarone-thyrotoxicosis-type-2-ar.mp4

## ملاحظة طبية
المحتوى توعوي ويستند إلى إرشادات الجمعية الأوروبية للغدد الصماء (ETA 2018) حول خلل الغدة المرتبط بالأميودارون. جرعة الكورتيزون، وقرار إيقاف الأميودارون، والتحضير للجراحة تُحدَّد فرديًا بالتنسيق بين أخصائي الغدد الصماء وأخصائي القلب، ولا تُغني التوعية عن الاستشارة الطبية.
