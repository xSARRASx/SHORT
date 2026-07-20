#!/usr/bin/env python3
"""
mix.py — construit assets/footage.mp4 (vidéo + voix + musique + SFX).

Étape 6 du pipeline (voir docs/GUIDE-TECHNIQUE.md §7).

Générique : aucune marque, aucun fichier codé en dur autre que des chemins par défaut
que tu adaptes ci-dessous (section CONFIG).

Réglages recommandés (à ajuster par projet) :
    VOICE_VOL   = 1.0   (ou facteur de normalisation vers -22/-23 dB)
    MUSIC_VOL   = 0.04  (musique TRÈS discrète — surtout ne pas monter)
    SWOOSH_VOL  = 0.18  (sur les transitions, ~0.35 s AVANT le mot)
    CASH_VOL    = 0.20  (sur les moments d'argent / billets)
    -> amix normalize=0, puis alimiter limit=0.97
    -> ne JAMAIS empiler plusieurs SFX sur le même instant

Usage :
    python3 scripts/mix.py            # utilise la CONFIG ci-dessous
"""
import subprocess

# ----------------------------- CONFIG (à adapter) -----------------------------
BASE = "assets"
VOICE = BASE + "/footage-voiceonly.mp4"                  # vidéo + voix seule
MUSIC = "sons/music.mp3"                                 # instrumental très discret
SWOOSH = "sons/swoosh1.wav"
CASH = "sons/cash.wav"
OUT = BASE + "/footage.mp4"

DUR = 90.537            # durée totale (s) — mets la durée réelle de ton rush

SWOOSH_AT = [27.55, 77.55]     # ~0.35 s AVANT chaque transition
CASH_AT = [71.15]              # instants "argent" / billets

VOICE_VOL, MUSIC_VOL, SWOOSH_VOL, CASH_VOL = 1.0, 0.04, 0.18, 0.20
# ------------------------------------------------------------------------------


def build():
    cmd = ["ffmpeg", "-y", "-i", VOICE, "-i", MUSIC]
    for _ in SWOOSH_AT:
        cmd += ["-i", SWOOSH]
    for _ in CASH_AT:
        cmd += ["-i", CASH]

    parts = [f"[0:a]volume={VOICE_VOL}[voc]"]
    labels = ["[voc]"]
    parts.append(
        f"[1:a]atrim=0:{DUR},asetpts=PTS-STARTPTS,volume={MUSIC_VOL},"
        f"afade=t=in:st=0:d=0.8,afade=t=out:st={DUR-1.6:.2f}:d=1.5[mus]"
    )
    labels.append("[mus]")

    i = 2
    for t in SWOOSH_AT:
        parts.append(f"[{i}:a]adelay={int(t*1000)}:all=1,volume={SWOOSH_VOL}[sw{i}]")
        labels.append(f"[sw{i}]")
        i += 1
    for t in CASH_AT:
        parts.append(f"[{i}:a]adelay={int(t*1000)}:all=1,volume={CASH_VOL}[ca{i}]")
        labels.append(f"[ca{i}]")
        i += 1

    fc = (
        ";".join(parts) + ";" + "".join(labels)
        + f"amix=inputs={len(labels)}:normalize=0:duration=first[mx];"
        + "[mx]alimiter=limit=0.97[aout]"
    )
    cmd += [
        "-filter_complex", fc,
        "-map", "0:v", "-c:v", "copy",
        "-map", "[aout]", "-c:a", "aac", "-b:a", "192k",
        "-movflags", "+faststart", OUT,
    ]
    print("ffmpeg:", " ".join(cmd))
    subprocess.run(cmd, check=True)
    print("OK ->", OUT)


if __name__ == "__main__":
    build()
