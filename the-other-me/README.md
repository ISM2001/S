# The Other Me — 39 s vertical short (1080×1920, 24 fps)

`the-other-me.mp4` was made entirely with free tools:

| Layer | Tool |
|---|---|
| Frames | Pollinations free API (Sana model), prompts in `scripts/shots.py`, chosen stills in `frames/` |
| Camera moves, grade, grain | ffmpeg (`scripts/render.py`): eased push-ins/drifts, crushed blacks, warm highlights, vignette, film grain, bulb flicker |
| Narration | Microsoft Edge neural TTS (`edge-tts`, en-US-ChristopherNeural, slowed and lowered) |
| Score + ambience | Synthesized from scratch in numpy/scipy (`scripts/score.py`): felt piano, string swell, drone; falls to silence at 0:31.5 before the final line |

Rebuild: `gen_images.sh` → copy picks to `WORK/pick/s1..s8.jpg`, TTS lines to `WORK/vo/t1..t9.wav`,
`python3 score.py WORK/music.wav WORK/amb.wav`, `python3 render.py WORK out.mp4`
(`SKIP_CLIPS=1` re-mixes audio only).
