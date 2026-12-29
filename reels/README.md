# Tiny Genius reels

Each video is a folder with `script.json` (the narration) and `render.py` (one drawing function per line).
`tools/engine.py` holds the narrator, captions, music, end card and video export.

House rules: just over 1 minute, a few funny beats, accurate facts, "Follow for more random facts" at the end.

## Make a video

`bash tools/setup.sh` installs everything and prints the Python and voice folder to use below.

```
cd reels
python tools/tts.py ice --models <voice folder>   # build/voice.wav + build/timings.json
python tools/sheet.py ice                         # build/sheet.jpg: check the layouts
python ice/render.py                              # ice.mp4
```

`tts.py` prints a "check" line when the speech checker heard something different from the script.
Captions and titles for each video are in `POSTING_KIT.txt`.

## script.json

- `cover`, `question`: two short lines each for the end screen. The last line uses scene `ask`.
- Each line has `scene` and `text`. Lines in a row with the same scene share one picture.
- `"who": "friend"` makes the sidekick say it.
- `sfx`: `[["boom", "boom"], ["pop", 0.3]]` plays a sound on a word, or that many seconds into the line.
  Sounds: whoosh, pop, ding, boing, buzz, beep, ticks, bubbles, boom.
