# Upload Instructions — Neuroticism Bilingual Article & Egyptian Arabic Reel

**Target repository:** `https://github.com/dr-mahmoud-younis/dr-mahmoud-younis.github.io` (branch: `main`)  
**Base commit patched:** `bc46915` (4 December 2026)  
**Live URL after upload:** `https://dr-mahmoud-younis.github.io/neuroticism-big-five-hidden-strengths-coping.html`

> **Note:** Arena does not currently offer a GitHub connector, so direct uploading from the assistant sandbox is not possible without credentials. All 6 drop-in files below are already formatted and patched against the live repository so you can publish in under a minute.

---

## Files to Upload (6 files in `site_upload/`)

| File | Action | Size | Purpose |
| :--- | :--- | :--- | :--- |
| `neuroticism-big-five-hidden-strengths-coping.html` | **Add new** | ~36 KB | Standalone bilingual (AR/EN) article with toggle, embedded vertical video, Egyptian transcript, Schema.org JSON-LD, and 5 verified PubMed/peer-reviewed references |
| `reel-neuroticism-big-five-ar.mp4` | **Add new** | ~9.8 MB | Web-optimized `720×1280` (9:16) vertical reel with Egyptian male voiceover & burned-in Arabic captions (fast mobile loading, well under GitHub's 25 MB web limit) |
| `reel-neuroticism-big-five-ar-poster.jpg` | **Add new** | ~132 KB | Vertical `720×1280` cover thumbnail for video player & Open Graph / WhatsApp sharing |
| `index.html` | **Replace** | ~748 KB | Adds the new video card at top of **Videos**, prepends **News** item (`11 → 12`), and prepends **Medical articles** item (`30 → 31`); keeps your existing NEO-PI-R 6-facets article and all other items intact |
| `articles.html` | **Replace** | ~12 KB | Adds the new bilingual article at the top of the articles list |
| `sitemap.xml` | **Replace** | ~4.5 KB | Adds the new article URL and updates `<lastmod>` to `2026-12-04` |

*(Optional: you do not need to upload this `UPLOAD_INSTRUCTIONS_NEUROTICISM_BIG_FIVE.md` file to the live site root. Full-bitrate 22 MB master videos in both 9:16 and 16:9 are also kept separately in `/home/user/` for YouTube / Instagram / TikTok posting.)*

---

## Option 1 — Upload via GitHub Web Browser (Fastest, 30 seconds)

1. Open [https://github.com/dr-mahmoud-younis/dr-mahmoud-younis.github.io](https://github.com/dr-mahmoud-younis/dr-mahmoud-younis.github.io) while signed in.
2. Click **Add file → Upload files**.
3. Drag and drop the **6 files** listed above into the upload box (upload directly to the **root** of the repository; replacing `index.html`, `articles.html`, and `sitemap.xml` works automatically).
4. Scroll down, enter a commit message such as:  
   `Add bilingual Neuroticism (Big Five) guide and Egyptian Arabic reel`
5. Select **Commit directly to the `main` branch** and click **Commit changes**.
6. Wait ~1–2 minutes for GitHub Pages to rebuild, then verify:
   - Homepage: `https://dr-mahmoud-younis.github.io/`
   - Arabic article: `https://dr-mahmoud-younis.github.io/neuroticism-big-five-hidden-strengths-coping.html`
   - English view: `https://dr-mahmoud-younis.github.io/neuroticism-big-five-hidden-strengths-coping.html?lang=en`
   - Articles index: `https://dr-mahmoud-younis.github.io/articles.html`

> **Important:** If you made any *newer* commits after `bc46915`, avoid overwriting `index.html`/`articles.html`/`sitemap.xml` blindly—merge those 3 entries instead.

---

## Option 2 — Upload via Git CLI

```bash
git clone https://github.com/dr-mahmoud-younis/dr-mahmoud-younis.github.io.git
cd dr-mahmoud-younis.github.io

# Copy the 6 files from site_upload/ into the repo root
cp /path/to/site_upload/neuroticism-big-five-hidden-strengths-coping.html .
cp /path/to/site_upload/reel-neuroticism-big-five-ar.mp4 .
cp /path/to/site_upload/reel-neuroticism-big-five-ar-poster.jpg .
cp /path/to/site_upload/index.html .
cp /path/to/site_upload/articles.html .
cp /path/to/site_upload/sitemap.xml .

git status
git add neuroticism-big-five-hidden-strengths-coping.html reel-neuroticism-big-five-ar.mp4 reel-neuroticism-big-five-ar-poster.jpg index.html articles.html sitemap.xml
git commit -m "Add bilingual Neuroticism (Big Five) guide and Egyptian Arabic reel"
git push origin main
```

---

## طريقة الرفع السريعة (بالعربية)

1. افتح المستودع على GitHub وأنت مسجّل الدخول: `github.com/dr-mahmoud-younis/dr-mahmoud-younis.github.io`
2. اضغط **Add file** ثم **Upload files**.
3. اسحب **الملفات الستة** من مجلد `site_upload/` وأفلتها في الجذر الرئيسي للموقع (سيتم تحديث `index.html` و`articles.html` و`sitemap.xml` تلقائيًا مع الحفاظ على مقال الجوانب الستة NEO-PI-R وكافة المقالات السابقة دون تغيير).
4. اضغط **Commit changes** على فرع `main`، وخلال دقيقة أو دقيقتين سيظهر المقال والفيديو مباشرة على الموقع.
