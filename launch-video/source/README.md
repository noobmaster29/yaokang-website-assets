# Launch video source
`v/film.html` is the whole animation (`render(t)` draws second t). Chinese and English copy is in the `text(...)` lines and the offer/end blocks.
1. `python music.py` writes `v/music.wav` (original, synthesised, 120 BPM, no samples).
2. `node rend.mjs still 8.6` saves a test frame as `v/f_8.6.jpg`.
3. `node rend.mjs seg 0 960 30 4 v/vid.mp4` renders all 32 s, then mux with the music using ffmpeg.
Site footage is real, captured from the live zh site on 2027-01-01 by cap.mjs / cap2.mjs; home page re-captured from Phase 2.12 (everyday hero photo) by caph.mjs.

Wide version: same film.html with `?wide`; run rend.mjs with env WIDE=1.
Music options: m_tea.py (A), m_cafe.py (B), m_drum.py (C), m_fx.py (effects only), all using mlib.py; music.py is the original beat. All original, no samples.
