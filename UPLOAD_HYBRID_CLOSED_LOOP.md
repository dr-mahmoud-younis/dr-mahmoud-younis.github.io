# Upload bundle: Hybrid closed-loop diabetes guide and Arabic reel

**Status: prepared locally only. Nothing has been committed or published.**

## Files to copy into the root of `dr-mahmoud-younis.github.io`

- `hybrid-closed-loop-system-guide.html` — bilingual Arabic/English medical article.
- `reel-hybrid-closed-loop-ar.mp4` — 1080 × 1920 vertical reel, Egyptian Arabic narration, Arabic captions burned in.
- `reel-hybrid-closed-loop-ar-poster.jpg` — reel preview poster.
- `index.html` — homepage with the new article record and reel card; based on the local working copy and preserves the locally added reflux feature.
- `articles.html` — medical articles listing with the new bilingual article.
- `sitemap.xml` — includes the new canonical article URL.

Keep the three site files together at the repository root. The video card and article use the exact filenames above. The page canonical URL is `https://dr-mahmoud-younis.github.io/hybrid-closed-loop-system-guide.html`.

## Optional accompanying reel/editing files

- `reel-hybrid-closed-loop-ar.srt` — timed Arabic captions for platforms that support sidecar captions.
- `reel-hybrid-closed-loop-ar.ass` — caption source used during video rendering.
- `hybrid-closed-loop-reel-voice.mp3` — narration audio.
- `hybrid-closed-loop-reel-script-ar.txt` — Arabic narration script.
- `hybrid-reel-scene-01.png` through `hybrid-reel-scene-07.png` — editable scene images.
- `build_hybrid_reel.py` — local video build script (requires Python, Pillow, and FFmpeg tooling).

## Before publishing

1. Review the medical wording, especially the device-specific priming safety advice and urgent-care language, against current local clinical guidance and the intended audience.
2. Preview the HTML and MP4 on mobile and desktop; confirm the MP4 plays and the poster loads.
3. Copy the six root files above into the repository root, inspect the diff, then commit and push using the repository's normal workflow.
4. After deployment, verify the article URL, homepage article/reel cards, articles listing, sitemap, video playback and browser console.

The article is general education, not individualized treatment advice; readers are directed to their diabetes team and device instructions. References and the 8 December 2026 date in the article should be checked if publication is delayed.
