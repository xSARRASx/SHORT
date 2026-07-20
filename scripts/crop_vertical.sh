#!/usr/bin/env bash
# crop_vertical.sh — met un rush au format vertical 1080x1920 / 30 fps.
#
# Détecte automatiquement :
#   - vidéo déjà verticale (hauteur >= largeur) -> simple redimensionnement
#   - vidéo paysage (largeur > hauteur)        -> crop centré puis redimensionnement
#
# Usage :
#   scripts/crop_vertical.sh RUSH.mp4 assets/footage-voiceonly.mp4
#
# Voir docs/GUIDE-TECHNIQUE.md §3 étape 2.
set -euo pipefail

IN="${1:?Usage: crop_vertical.sh entree.mp4 sortie.mp4}"
OUT="${2:?Usage: crop_vertical.sh entree.mp4 sortie.mp4}"

# Dimensions de la source
read -r W H < <(ffprobe -v error -select_streams v:0 \
  -show_entries stream=width,height -of csv=p=0:s=x "$IN" | tr 'x' ' ')

echo "Source : ${W}x${H}"

if [ "$W" -gt "$H" ]; then
  # Paysage -> crop centré à la bonne largeur (ratio 9:16 = 0.5625) puis scale
  CROP_W=$(python3 -c "print(int(round($H*9/16)) - (int(round($H*9/16))%2))")
  CROP_X=$(python3 -c "print(($W-$CROP_W)//2)")
  echo "Paysage détecté -> crop=${CROP_W}:${H}:${CROP_X}:0 puis scale=1080:1920"
  VF="crop=${CROP_W}:${H}:${CROP_X}:0,scale=1080:1920,setsar=1,fps=30"
else
  echo "Vertical détecté -> scale=1080:1920"
  VF="scale=1080:1920,setsar=1,fps=30"
fi

ffmpeg -y -i "$IN" -vf "$VF" \
  -g 30 -keyint_min 30 -sc_threshold 0 \
  -c:v libx264 -preset medium -crf 18 \
  -c:a aac -b:a 192k "$OUT"

echo "OK -> $OUT"
echo "⚠️  Vérifie sur une frame que le sujet est bien centré (sinon ajuste CROP_X à la main)."
