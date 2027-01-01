# NotebookLM-style Reel Generator — Scene-by-Scene Workflow

This bundle includes a reusable, deterministic pipeline that turns one medical source note into a vertical Arabic explainer reel where **every scene explains one idea** with its own visual diagram, on-screen explanation, Egyptian Arabic narration, and synced captions.

## How it works (5 steps)

1. **Source → scene plan (`scenes_data.py`)**
   Each entry in `SCENES` holds: `tag`, `title`, `explain` (the short on-screen explanation), `visual` (diagram key), and `voice` (Egyptian Arabic narration for that scene).
   Rule of thumb: one clinical idea per scene, 9 scenes ≈ 3–4 minutes, ~40–55 spoken words per scene.

2. **Egyptian Arabic male voice (`add_voice` + `generate_speech`)**
   - Register an `ar-EG` masculine educational voice once, keep its `voice_id`.
   - Generate **one MP3 per scene** (`voice/scene-01.mp3` … `scene-09.mp3`) so the video and captions can be timed to the *actual* speech duration, not estimates.
   - Spell out dosages and abbreviations phonetically in Arabic for natural Egyptian pronunciation (e.g. «تلاتين لأربعين ملليجرام» rather than «30–40 mg»).

3. **Render visual explanations (`build_reel.py`)**
   Cairo fonts + Pillow/RAQM render 1080×1920 frames matching the site palette (`#f7f5f0`, `#12303a`, `#9a7a2e`). Each `visual` key maps to a dedicated diagram function (`diagram_intro`, `diagram_compare`, `diagram_mechanism`, `diagram_diagnosis`, `diagram_steroids`, `diagram_withdrawal`, `diagram_thionamide`, `diagram_surgery`, `diagram_summary`). Add a new diagram function and a `SCENES` entry to extend the pipeline.
   - Avoid Unicode symbols missing from Cairo (`↓ ↑ ← ⇒ ✗`); draw arrows/crosses as vectors instead.
   - Write numeric dose ranges in words to avoid RTL bidi reordering.

4. **Sync audio, captions and video**
   `build_reel.py` measures each MP3 with ffmpeg, inserts a 0.35 s beat between scenes, splits each scene's narration into short caption cues proportional to character length, writes `.ass` (burned in), `.srt` and `.vtt` (web player), and concatenates the frames at exact per-scene durations into H.264/AAC 1080×1920 with `+faststart`.

5. **Publish**
   The generated `<video>` + `<track>` goes into the bilingual article page and the homepage `#v` section; the scene PNGs power the expandable «دليل المشاهد / Scene-by-scene guide» on the article page.

## Re-run for a new topic

```bash
# 1. Edit SCENES in scenes_data.py with the new topic's 9 scenes
# 2. Generate voice/scene-01.mp3 .. voice/scene-09.mp3 with the same voice_id
# 3. Add diagram function(s) in build_reel.py if the topic needs new visuals
python3 build_reel.py
```

Outputs: 9 scene PNGs, poster JPG, MP4, ASS/SRT/VTT, script TXT, and `storyboard.md`.
