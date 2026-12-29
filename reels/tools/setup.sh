#!/usr/bin/env bash
# One-time setup on a fresh machine: Python packages + voice files. Usage: bash reels/tools/setup.sh [folder]
set -euo pipefail
dir="${1:-$HOME/.tiny-genius}"
command -v ffmpeg >/dev/null || { echo "ffmpeg is missing: install it first"; exit 1; }
mkdir -p "$dir/models"
if [ ! -x "$dir/venv/bin/python" ]; then
  if command -v uv >/dev/null; then uv venv -q -p 3.12 "$dir/venv"; else python3.12 -m venv "$dir/venv"; fi
fi
pkgs="pillow numpy soundfile kokoro-onnx faster-whisper"
if command -v uv >/dev/null; then uv pip install -q -p "$dir/venv/bin/python" $pkgs; else "$dir/venv/bin/pip" install -q $pkgs; fi
base=https://huggingface.co/onnx-community/Kokoro-82M-v1.0-ONNX/resolve/main
get() { [ -s "$dir/models/$2" ] || { curl -fsSL "$base/$1" -o "$dir/models/$2.part" && mv "$dir/models/$2.part" "$dir/models/$2"; }; }
get onnx/model.onnx model.onnx
get voices/am_michael.bin am_michael.bin      # narrator
get voices/af_heart.bin af_heart.bin          # sidekick
echo "ready: python = $dir/venv/bin/python   voices = $dir/models"
