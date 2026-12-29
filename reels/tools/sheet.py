"""Render one late still per scene and tile them for layout review.

Usage: python sheet.py <reel_dir>  ->  <reel_dir>/build/sheet.jpg
"""
import json, subprocess, sys
from pathlib import Path
from PIL import Image

reel = Path(sys.argv[1]); build = reel / "build"
lines = json.loads((build / "timings.json").read_text())["lines"]
for f in build.glob("still_*.png"):
    f.unlink()
times = ",".join(f"{ln['s'] + 0.85 * (ln['e'] - ln['s']):.2f}" for ln in lines)
subprocess.run([sys.executable, str(reel / "render.py"), "--stills", times], check=True)
files = sorted(build.glob("still_*.png")); cols, w, h = 6, 330, 586
sheet = Image.new("RGB", (cols * w, -(-len(files) // cols) * h))
for i, f in enumerate(files):
    sheet.paste(Image.open(f).resize((w, h), Image.LANCZOS), (i % cols * w, i // cols * h))
sheet.save(build / "sheet.jpg", quality=88)
