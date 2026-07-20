# 🎬 SHORT — fabriquer des vidéos courtes verticales (avec l'IA)

Boîte à outils **générique** pour monter des **shorts verticaux** (Reels / TikTok / Shorts) à
partir d'un rush, avec **Claude Code** + **HyperFrames** + **ffmpeg** + **Whisper**.
Pas lié à une marque : tu mets **ton** style dans un fichier de thème et le même moteur s'applique
à n'importe quelle vidéo.

## 👉 Tu débutes ? Commence ici
Lis **[`docs/GUIDE-DEBUTANT.md`](docs/GUIDE-DEBUTANT.md)** — écrit pour quelqu'un qui n'a **jamais**
fait de montage, ni avec l'IA ni tout court. On part de zéro, en français, pas à pas.

## 📚 Les documents
| Fichier | Pour qui | Contenu |
|---|---|---|
| [`docs/GUIDE-DEBUTANT.md`](docs/GUIDE-DEBUTANT.md) | **Toi (débutant)** | Comprendre le montage IA, le lexique, la recette en 9 étapes, comment parler à l'assistant |
| [`docs/GUIDE-TECHNIQUE.md`](docs/GUIDE-TECHNIQUE.md) | L'assistant | Le « comment » exact : commandes ffmpeg, moteur, effets, mix son |

## 📁 Ce qu'il y a dans le dépôt
```
SHORT/
├── README.md                 # tu es ici
├── docs/                     # les guides
├── scripts/                  # petits programmes réutilisables
│   ├── crop_vertical.sh      #   -> met un rush au format 1080x1920
│   ├── whisper_transcribe.py #   -> transcrit la voix en texte horodaté
│   └── mix.py                #   -> mélange voix + musique + bruitages
├── short-template/           # dossier de DÉPART à copier pour chaque short
│   ├── index.html            #   -> le moteur (captions, transitions, outro)
│   ├── theme.js              #   -> TES couleurs / police / logo (le seul à changer)
│   └── assets/               #   -> tes vidéos, images, logo
├── sons/                     # musique + bruitages (swoosh, cash…)
└── VERSION FINALE SHORT/     # les vidéos finies, prêtes à publier
```

## ⚡ Démarrage rapide
1. Installe les outils (voir `docs/GUIDE-DEBUTANT.md` Partie 2).
2. Copie le dossier de départ : `cp -r short-template short-01`
3. Ouvre Claude Code dans le projet : `claude`
4. Donne-lui ton rush et dis : *« fais-moi un short vertical de ce clip, dans mon thème »*.
5. Regarde, corrige, livre. 🐰

> Règle d'or : garde le **même thème** (`theme.js`) sur tout un projet — c'est ce qui donne un
> rendu cohérent et « pro ». Nouveau projet → nouveau thème.
