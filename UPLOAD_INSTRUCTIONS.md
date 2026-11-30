# تعليمات الرفع — Upload Instructions (المرة الثانية — Round 2)

**سبب هذه الجولة:** الملفات المرفوعة سابقًا كانت نسخة قديمة (قبل دمج الفيديو)، ولم يكن صفحة الرئيسية (index.html) ضمن الحزمة إطلاقًا — لذلك المقال لا يظهر في الصفحة الرئيسية، والفيديو غير موجود على الموقع (روابطه تعطي 404).
**Why this round:** the files uploaded earlier were the old package (before the reel was integrated), and `index.html` was never part of any package — so the article does not appear on the homepage, and the reel files are missing (404).

## الملفات المطلوب رفعها — Files to upload (4 files only)

| # | الملف / File | الوصف / What it is |
|---|------|-----------|
| 1 | `index.html` | الصفحة الرئيسية المحدّثة: الفيديو الجديد أول قائمة «فيديوهات» + رابط المقال في قائمة المقالات أسفل الصفحة — Updated homepage: reel first in the Videos section + article link in the articles list at the bottom |
| 2 | `pentoxifylline-as-an-adjunctive-strategy-for-persistent.html` | نسخة المقال مع الفيديو مدمجًا بعد المقدمة في النسختين العربية والإنجليزية — Article page WITH the reel embedded after the intro in both AR and EN sections |
| 3 | `reel-pentoxifylline.mp4` | الفيديو القصير (~5.8 MB) — the reel video (~5.8 MB) |
| 4 | `reel-pentoxifylline.jpg` | صورة الغلاف (poster) — the poster image |

> ملفا `articles.html` و `sitemap.xml` موجودان بالفعل على الموقع بنسخة صحيحة — لا حاجة لرفعهما مرة أخرى.
> `articles.html` and `sitemap.xml` are already correct on the live site — no need to upload them again.

## طريقة الرفع — How to upload

1. افتح https://github.com/dr-mahmoud-younis/dr-mahmoud-younis.github.io
2. **Add file → Upload files** — اسحب الملفات الأربعة من هذا المجلد معًا (index.html والمقال يحلّان محل الموجودَين، والفيديو والغلاف يُضافان جديدًا) — drag all 4 files together (index.html and the article replace the existing ones; the video and poster are new)
3. مهم: تأكد أن أسماء الملفات كما هي بالضبط بعد الرفع (بدون أرقام أو أقواس مضافة) — important: make sure filenames stay exactly as they are (no added numbers or parentheses)
4. رسالة الالتزام — Commit message: `Add pentoxifylline reel to homepage and article, update article with video embeds`

## التحقق — Verify (انتظر ~1 دقيقة ثم Ctrl+F5 / wait ~1 min then Ctrl+F5)

- الصفحة الرئيسية: https://dr-mahmoud-younis.github.io/ — الفيديو أول عنصر في قسم «فيديوهات»، والمقال في قائمة المقالات أسفل الصفحة — homepage: reel first under "Videos", article in the list at the bottom
- صفحة المقال: https://dr-mahmoud-younis.github.io/pentoxifylline-as-an-adjunctive-strategy-for-persistent.html — الفيديو يظهر بعد المقدمة (عربي وإنجليزي) ويشتغل بصوت مصري — reel visible after the intro in both languages, plays with Egyptian voice
- الفيديو مباشرة: https://dr-mahmoud-younis.github.io/reel-pentoxifylline.mp4 — يجب أن يعمل (كان 404) — must load (was 404)
