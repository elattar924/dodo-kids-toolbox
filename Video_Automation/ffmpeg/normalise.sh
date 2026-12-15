#!/usr/bin/env bash
# Normalise the audio of a finished video to -14 LUFS (YouTube target).
# usage: normalise.sh input.mp4 output.mp4
set -euo pipefail

IN="${1:?input required}"
OUT="${2:?output required}"

ffmpeg -y -i "$IN" \
  -af "loudnorm=I=-14:TP=-1.5:LRA=11" \
  -c:v copy -c:a aac -b:a 192k \
  "$OUT"

echo "wrote $OUT"
