"""Voice a reel offline: script.json -> build/voice.wav + build/timings.json (word timings).

Usage: python tts.py <reel_dir> --models <dir with model.onnx and <voice>.bin>
Voice model: Kokoro-82M ONNX. Word timings: faster-whisper, matched back to the script text.
"""
import argparse, difflib, hashlib, json, re
from pathlib import Path
import numpy as np
import soundfile as sf
from faster_whisper import WhisperModel
from kokoro_onnx import Kokoro

GAP, LEAD = 0.22, 0.15        # silence between lines / before the first one
norm = lambda w: re.sub(r"[^a-z0-9]", "", w.lower())


def trim(a, sr, db=-42):
    n = int(sr * 0.01)
    rms = np.array([np.sqrt((a[i:i + n] ** 2).mean()) for i in range(0, len(a) - n, n)])
    loud = np.flatnonzero(rms > 10 ** (db / 20))
    return a[max(0, loud[0] * n - n):(loud[-1] + 3) * n]


def tighten(a, sr, longest=0.32, db=-42):
    """Shorten pauses inside a line so the video never goes quiet for long."""
    n = int(sr * 0.01); keep, run = [], 0
    for i in range(0, len(a), n):
        b = a[i:i + n]
        run = run + 1 if np.sqrt((b ** 2).mean()) < 10 ** (db / 20) else 0
        if run * 0.01 <= longest:
            keep.append(b)
    return np.concatenate(keep)


def word_times(text, heard, dur):
    """Give each script word a time; words Whisper wrote differently are spread across the gap."""
    ws = text.split(); t = [None] * len(ws)
    sm = difflib.SequenceMatcher(a=[norm(w) for w in ws], b=[norm(h.word) for h in heard], autojunk=False)
    for a, b, n in sm.get_matching_blocks():
        for k in range(n):
            t[a + k] = (heard[b + k].start, heard[b + k].end)
    i = 0
    while i < len(ws):
        if t[i]:
            i += 1; continue
        j = i
        while j < len(ws) and not t[j]:
            j += 1
        s = t[i - 1][1] if i else 0.0
        e = t[j][0] if j < len(ws) else dur
        size = [len(w) for w in ws[i:j]]; at = s
        for k, c in zip(range(i, j), size):
            d = max(e - s, 0.05) * c / sum(size); t[k] = (at, at + d); at += d
        i = j
    return ws, t, sm.ratio()


ap = argparse.ArgumentParser(); ap.add_argument("reel", type=Path); ap.add_argument("--models", type=Path, required=True)
args = ap.parse_args()
script = json.loads((args.reel / "script.json").read_text(encoding="utf-8-sig"))
build = args.reel / "build"; build.mkdir(exist_ok=True)
cast = {None: (script["voice"], script.get("speed", 1.0)), "friend": ("af_heart", 1.1)}   # who -> voice, speed
cache = build / "lines"; cache.mkdir(exist_ok=True)      # unchanged lines are not voiced again
np.savez(build / "voices.npz", **{v: np.fromfile(args.models / f"{v}.bin", dtype=np.float32).reshape(-1, 1, 256)
                                  for v, _ in cast.values()})
tts = Kokoro(str(args.models / "model.onnx"), str(build / "voices.npz"))
asr = WhisperModel("base.en", device="cpu", compute_type="int8")

audio, lines, at, SR = [], [], LEAD, 24000
audio.append(np.zeros(int(LEAD * SR), np.float32))
for ln in script["lines"]:
    voice, speed = cast[ln.get("who")]
    f = cache / (hashlib.sha1(f"{voice}|{speed}|{ln['text']}".encode()).hexdigest()[:16] + ".wav")
    if not f.exists():
        a, sr = tts.create(ln["text"], voice=voice, speed=speed, lang="en-us")
        assert sr == SR
        sf.write(f, np.asarray(a, np.float32).squeeze(), SR)
    a = sf.read(f, dtype="float32")[0]
    a = a / np.abs(a).max() * 0.89                       # same level for both voices
    a = tighten(trim(np.asarray(a, np.float32).squeeze(), SR), SR); dur = len(a) / SR
    a16 = np.interp(np.arange(0, dur, 1 / 16000), np.arange(len(a)) / SR, a).astype(np.float32)
    heard = [w for s in asr.transcribe(a16, word_timestamps=True, language="en")[0] for w in s.words]
    ws, t, match = word_times(ln["text"], heard, dur)
    if match < 0.9:
        print(f"  check '{ln['scene']}' ({match:.2f}): heard {''.join(h.word for h in heard)}")
    lines.append({"scene": ln["scene"], "who": ln.get("who"), "text": ln["text"], "s": at, "e": at + dur,
                  "words": [{"w": w, "s": at + s, "e": at + e} for w, (s, e) in zip(ws, t)]})
    audio += [a, np.zeros(int(GAP * SR), np.float32)]
    at = sum(map(len, audio)) / SR
v = np.concatenate(audio[:-1]); v = v / np.abs(v).max() * 0.89
sf.write(build / "voice.wav", v, SR)
(build / "timings.json").write_text(json.dumps({"total": len(v) / SR, "lines": lines}, indent=1))
print(f"{script['title']}: {len(v) / SR:.2f}s")
