# Tiny Genius reels

Each video is a folder with `script.json` (the narration) and `render.py` (one drawing function per line).
`tools/engine.py` holds the narrator, captions, music, end card and video export.

House rules: just over 1 minute, a few funny beats, accurate facts, "Follow for more random facts" at the end.

## Make a video

Needs ffmpeg and Python 3.12: `pip install pillow numpy soundfile kokoro-onnx faster-whisper`

Voice files go in one folder, from `onnx-community/Kokoro-82M-v1.0-ONNX` on Hugging Face:
`onnx/model.onnx` and `voices/am_michael.bin`.

```
cd reels
python tools/tts.py ice --models <voice folder>   # build/voice.wav + build/timings.json
python tools/sheet.py ice                         # build/sheet.jpg: check the layouts
python ice/render.py                              # ice.mp4
```

`tts.py` prints a "check" line when the speech checker heard something different from the script.
Captions and titles for each video are in `POSTING_KIT.txt`.
