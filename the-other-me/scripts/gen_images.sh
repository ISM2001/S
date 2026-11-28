#!/bin/bash
# Usage: gen_images.sh OUTDIR SEED [shot ...]   — free Flux images via Pollinations
OUT=$1; SEED=$2; shift 2; mkdir -p "$OUT"
DIR=$(dirname "$0")
for s in "$@"; do
  P=$(cd "$DIR" && python3 -c "import shots,urllib.parse;print(urllib.parse.quote(shots.SHOTS['$s']))")
  for try in 1 2 3; do
    code=$(curl -s -m 180 -o "$OUT/${s}_$SEED.jpg" -w '%{http_code}' \
      "https://image.pollinations.ai/prompt/$P?width=1080&height=1920&seed=$SEED&nologo=true&enhance=false")
    [ "$code" = 200 ] && break; sleep 47
  done
  sleep 46; echo "$s seed=$SEED http=$code $(stat -c%s "$OUT/${s}_$SEED.jpg")"
done
