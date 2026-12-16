#!/usr/bin/env bash
# Installs what a fresh workspace needs. Safe to run twice.
set -e
cd "$(dirname "$0")/.."; mkdir -p .cache; cd .cache
pip install --break-system-packages -q kokoro-onnx soundfile scipy playwright 2>&1 | grep -iv warn || true
B=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0
for f in kokoro-v1.0.int8.onnx voices-v1.0.bin; do [ -s $f ] || curl -fsSL -o $f $B/$f; done
which google-chrome chromium chromium-browser 2>/dev/null | head -1 || true
which ffmpeg; echo setup ok
