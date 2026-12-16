# Upload bundle: Charcot foot article and Arabic reel

**Prepared locally for upload; not committed or published.**

## Put these files in the root of `dr-mahmoud-younis/dr-mahmoud-younis.github.io`

- `charcot-foot-hot-red-swollen-guide.html` — bilingual Arabic/English article.
- `reel-charcot-foot-ar.mp4` — 9:16 Arabic reel, Egyptian male narration, Arabic captions burned in, warm cream background; names the knee-high Air Walker Boot as a clinician-selected option rather than calling every device a cast.
- `reel-charcot-foot-ar-poster.jpg` — video poster.
- `index.html` — homepage feed and video section updated; Charcot is first in the video section and first in the article feed.
- `articles.html` — new bilingual article listed first.
- `sitemap.xml` — new canonical article URL added.

The homepage video card references the MP4 and poster by these exact filenames. The article canonical URL is `https://dr-mahmoud-younis.github.io/charcot-foot-hot-red-swollen-guide.html`.

## Optional editing / caption files

- `charcot-foot-reel-script-ar.txt` — Arabic narration script.
- `charcot-foot-reel-voice.mp3` — narration audio.
- `reel-charcot-foot-ar.srt` — timed Arabic captions.
- `reel-charcot-foot-ar.ass` — styled subtitle source used in rendering.
- `charcot-reel-scene-01.png` through `charcot-reel-scene-06.png` — reel scene cards.
- `build_charcot_reel.py` — local render script (needs Python, Pillow and FFmpeg tooling).

## Clinical wording note

The article clarifies “protect first, image promptly”: a clinician should start appropriate knee-high immobilization/offloading at suspicion while imaging is arranged—not self-casting or self-prescribing a boot. It distinguishes a fitted knee-high walker (Air Walker Boot) from a total-contact cast; some boots are removable, and the care team selects and secures the device. A >2°C side-to-side temperature difference is described as a useful serial monitoring marker, not a stand-alone diagnostic or stop-treatment rule. Ulcer/infection red flags are included.

## Before publishing

1. Review the clinical copy and local referral instructions for the intended audience.
2. Copy the six required site files above to the repository root; inspect the diff to ensure the homepage card is the first `.vid` after the Videos heading.
3. Commit/push using the normal repository workflow.
4. After deployment, check the canonical article link, article list, sitemap and first video card, and play the MP4 on mobile and desktop.

No publication has been performed by this preparation step.
