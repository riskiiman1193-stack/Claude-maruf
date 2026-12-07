Proyek HyperFrames video #2 PSAK 118 (POV wawancara).
- `assets/base.mp4`: 3 klip Omni (seq1a, seq2b, seq3) di-upscale 1080x1920/30fps + freeze 1 dtk, audio −14 LUFS.
- `src/sN.html` memakai penanda `/*SHARED*/` yang diganti isi `shared.css.txt` menjadi `compositions/sN.html`.
- Subtitle: `python3 -I ../subtitle/build_captions.py ../subtitle/words.json ../subtitle/captions.json compositions/captions.html 31`
- Render: `npx hyperframes render --output out.mp4`
