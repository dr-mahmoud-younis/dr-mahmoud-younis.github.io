# Upload Instructions — Elevated Androstenedione With Normal DHEAS

**Target repository:** `https://github.com/dr-mahmoud-younis/dr-mahmoud-younis.github.io` (branch `main`)  
**Prepared:** 7 December 2026  
**Live article after upload:** `https://dr-mahmoud-younis.github.io/elevated-androstenedione-normal-dheas.html`

> Arena does not currently provide a GitHub connector for this conversation, and no GitHub credentials are available in the sandbox. The drop-in files are ready, but the final commit must be made by the repository owner.

## Files to upload to the repository root

| File | Action | Purpose |
|---|---|---|
| `elevated-androstenedione-normal-dheas.html` | Add | Standalone bilingual AR/EN article with language toggle, embedded vertical reel, transcript, Schema.org data, and references |
| `reel-elevated-androstenedione-normal-dheas-ar.mp4` | Add | 720×1280 vertical reel, Egyptian Arabic voiceover, about 1:50, H.264/AAC |
| `reel-elevated-androstenedione-normal-dheas-ar-poster.jpg` | Add | Vertical cover image |
| `index.html` | Replace | Adds the article to Medical articles (article posts removed from News) and the reel to Videos; video count 16 → 17 |
| `articles.html` | Replace | Adds the article at the top of the medical articles list |
| `sitemap.xml` | Replace | Adds the new URL and updates lastmod to 2026-12-07 |

Optional source files included in this folder: Arabic and English Markdown articles and the Arabic reel script.

## Fast browser upload

1. Open the repository while signed in.
2. Choose **Add file → Upload files**.
3. Upload the six required files directly to the repository root.
4. Commit to `main` with a message such as `Add bilingual androstenedione/DHEAS guide and Arabic reel`.
5. Wait 1–2 minutes for GitHub Pages, then check the homepage and article URL above.

## Optional Git CLI upload

```bash
git clone https://github.com/dr-mahmoud-younis/dr-mahmoud-younis.github.io.git
cd dr-mahmoud-younis.github.io
cp /path/to/site_upload/* .
git add elevated-androstenedione-normal-dheas.html reel-elevated-androstenedione-normal-dheas-ar.mp4 reel-elevated-androstenedione-normal-dheas-ar-poster.jpg index.html articles.html sitemap.xml
git commit -m "Add bilingual androstenedione/DHEAS guide and Arabic reel"
git push origin main
```

If the repository has newer commits, merge the three new entries into the latest `index.html`, `articles.html`, and `sitemap.xml` instead of overwriting newer work.
