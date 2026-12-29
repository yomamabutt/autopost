"""Get the HyperFrames project ready: mix the sound and write the word timings.
Usage: python tools/hf/build.py <reel_dir> <path to gsap.min.js>   (run tools/tts.py on the reel first)"""
import json, shutil, subprocess, sys
from pathlib import Path
HF = Path(__file__).resolve().parent; TOOLS = HF.parent; HERE = Path(sys.argv[1]).resolve(); B = HERE / "build"
sys.path.insert(0, str(TOOLS))
import engine as en
script = json.loads((HERE / "script.json").read_text()); tim = json.loads((B / "timings.json").read_text())
lines, total = tim["lines"], round(tim["total"] + 1.4, 2)
events = [(b["s"] - 0.25, "whoosh", 0.2) for a, b in zip(lines, lines[1:]) if a["scene"] != b["scene"]]; hits = []
for src, ln in zip(script["lines"], lines):
    for name, at in src.get("sfx", []):
        t = en.word_t(ln, at) if isinstance(at, str) else ln["s"] + at
        events.append((t, name, 0.34)); hits += [round(t, 3)] if name in ("boom", "buzz") else []
en.make_music(B / "music.wav", total, bpm=112); en.make_sfx(B / "sfx.wav", events, total)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", B / "voice.wav", "-i", B / "music.wav", "-i", B / "sfx.wav", "-filter_complex",
    f"[0:a]{script.get('voice_fx', 'anull')},apad[v];[1:a]volume=0.10[m];[v][m][2:a]amix=inputs=3:duration=shortest:normalize=0,acompressor=threshold=-18dB:ratio=3:attack=5:release=80:makeup=2,loudnorm=I=-14:TP=-1.5:LRA=7,aresample=48000[a]",
    "-map", "[a]", B / "mix.wav"], check=True)
(B / "data.js").write_text("const DATA=" + json.dumps({"total": total, "hits": hits, "lines": [{k: l.get(k) for k in ("scene", "who", "s", "e", "words")} for l in lines]}) + ";")
shutil.copy(TOOLS / "ArchivoBlack-Regular.ttf", B / "font.ttf"); shutil.copy(HF / "base.js", B / "base.js"); shutil.copy(sys.argv[2], B / "gsap.min.js")
mv = {n: json.loads((TOOLS / "moves" / f"{n}.json").read_text()) for n in script.get("moves", [])}   # recorded moves the reel asks for
(B / "moves.js").write_text((HF / "moves.js").read_text() + "const MV=" + json.dumps(mv, separators=(",", ":")) + ";" if mv else "")
page = HERE / "index.html"; import re
page.write_text(re.sub(r'data-duration="[\d.]+"', f'data-duration="{total}"', (HF / "index.html").read_text()))
print("ready", total)
