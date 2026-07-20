#!/usr/bin/env python3
"""
Transcription Whisper -> segments.json (mots horodatés, français).

Étape 3 du pipeline (voir docs/GUIDE-PIPELINE-SHORTS.md §3).

Prérequis :
    pip3 install -U openai-whisper

Usage :
    # 1) extraire l'audio du rush
    ffmpeg -y -i "RUSH.mp4" -vn -ac 1 -ar 16000 audio16k.wav
    # 2) transcrire
    python3 scripts/whisper_transcribe.py audio16k.wav segments.json

⚠️ Erreur récurrente : « location courte durée » entendu « quand tout durait ».
   TOUJOURS relire et corriger le texte des captions à la main.
"""
import sys
import json

import whisper


def main():
    audio = sys.argv[1] if len(sys.argv) > 1 else "audio16k.wav"
    out = sys.argv[2] if len(sys.argv) > 2 else "segments.json"
    model_name = sys.argv[3] if len(sys.argv) > 3 else "small"

    m = whisper.load_model(model_name)
    r = m.transcribe(audio, language="fr", word_timestamps=True, verbose=False)
    segs = [
        {"s": round(s["start"], 2), "e": round(s["end"], 2), "text": s["text"].strip()}
        for s in r["segments"]
    ]
    with open(out, "w") as f:
        f.write(json.dumps(segs, ensure_ascii=False, indent=1))
    print("segments:", len(segs))


if __name__ == "__main__":
    main()
