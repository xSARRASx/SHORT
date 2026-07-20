# 🎬 Guide technique — pipeline de shorts verticaux (générique)

> Version détaillée **pour l'assistant** (le « comment » exact). Débutant ? Lis d'abord
> `GUIDE-DEBUTANT.md`. Ce document n'est lié à **aucune marque** : le style est piloté par
> `short-template/theme.js`.
>
> **Règle d'or** : sur un même projet, garder le même thème et les mêmes effets. Nouveau projet →
> nouveau `theme.js`.

---

## 0. Ce qu'on fabrique
- Format : **vertical 9:16, 1080×1920, 30 fps** (Reels/TikTok/Shorts).
- Contenu : un rush (talking-head, interview, voix off…) « habillé » de **captions cinétiques** +
  **effets synchronisés à la voix**.
- Durée typique : 15 à 95 s.
- Montage : **HyperFrames** (page HTML animée rendue en MP4). Assistant : **Claude Code**.

Idée directrice : la vidéo brute reste **en dessous** ; par-dessus on ajoute captions, mots-clés,
transitions et effets **au bon moment** de la voix.

---

## 1. Prérequis
```bash
brew install ffmpeg                    # macOS (Linux : apt/dnf install ffmpeg)
pip3 install -U openai-whisper
npm install -g @anthropic-ai/claude-code
```
HyperFrames via npx (version figée) :
```bash
npx --yes hyperframes@0.6.112 render   # rend le short du dossier courant
npx --yes hyperframes@0.6.112 lint     # vérifie la composition
```
> Garder la version `0.6.112` pour un résultat stable. Un short = un sous-dossier (`short-01`…),
> copié depuis `short-template/`.

### Structure d'un dossier short
```
short-XX/
├── index.html            # LA composition (timeline + visuel)
├── theme.js              # LE thème (couleurs, police, logo) — seul fichier à changer par projet
├── assets/
│   ├── footage.mp4               # vidéo 1080x1920 + AUDIO MIXÉ
│   ├── footage-voiceonly.mp4     # vidéo 1080x1920 + voix seule (avant mix)
│   ├── logo.png                  # logo (optionnel)
│   └── ... (icônes, images…)
└── renders/              # MP4 rendus
```

---

## 2. Le thème (DA configurable) — `theme.js`
Tout le style vient d'**un seul fichier**. `theme.js` définit `window.THEME` et injecte les
variables CSS (`--accent`, `--dark`, `--cap-size`…). Voir `short-template/theme.js`.

Principes (indépendants de la marque) :
- Police extra-bold (900), captions blanches centrées en bas, gros `text-shadow`.
- Mots importants = surlignage **accent** qui balaie (`background-size` 0%→100%).
- Mots-clés = pastilles `dark` semi-transparentes.
- Transitions = flou du fond (blur) + flash + MOT géant + swoosh.
- Outro = logo sur fond clair (`cream`), **uniquement à la fin**.

Règles valables pour tout projet :
- ❌ Ne jamais **déformer/étirer** une image.
- ❌ Pas de **co-branding** non autorisé : pour une marque tierce, vraies captures + logo officiel
  en coin (usage nominatif), jamais un faux « X × Y ».
- ✅ Cohérence : mêmes effets, mêmes couleurs sur un projet.

---

## 3. Pipeline étape par étape
> Rush → recadrage 9:16 → transcription → composition HTML → mix son → rendu → vérif → livraison.

### Étape 1 — Récupérer le rush
Vrai fichier sur le disque. ⚠️ Une image **collée dans le chat** ou un fichier `@`-attaché n'est
**pas** lisible : la faire enregistrer / télécharger en local.

### Étape 2 — Recadrer en 9:16
Sonder : `ffprobe -v error -select_streams v:0 -show_entries stream=width,height "rush.mp4"`

Cas A — paysage 16:9 (ex. 3840×2160) → crop centré :
```bash
ffmpeg -y -i "RUSH.mp4" \
  -vf "crop=1216:2160:1312:0,scale=1080:1920,setsar=1,fps=30" \
  -g 30 -keyint_min 30 -sc_threshold 0 -c:v libx264 -preset medium -crf 18 \
  -c:a aac -b:a 192k assets/footage-voiceonly.mp4
```
Cas B — déjà vertical (ex. 1728×3072) → juste redimensionner :
```bash
ffmpeg -y -i "RUSH.mp4" -vf "scale=1080:1920,setsar=1,fps=30" \
  -c:v libx264 -preset medium -crf 18 -c:a aac -b:a 192k assets/footage-voiceonly.mp4
```
> Helper : `scripts/crop_vertical.sh RUSH.mp4 assets/footage-voiceonly.mp4` (détecte le cas).
> Vérifier que le sujet est **centré** ; sinon décaler le `x` du crop.

### Étape 3 — Transcription (Whisper)
```bash
ffmpeg -y -i "RUSH.mp4" -vn -ac 1 -ar 16000 audio16k.wav
python3 scripts/whisper_transcribe.py audio16k.wav segments.json fr
```
> Toujours **relire/corriger** le texte des captions (Whisper se trompe sur les mots proches).

### Étape 4 — Mesurer & normaliser la voix
```bash
ffmpeg -i "RUSH.mp4" -af volumedetect -vn -f null - 2>&1 | grep mean_volume
```
Cible : mean ≈ **-22 / -23 dB**. Ajuster `VOICE_VOL` (×2.0 si -29 dB, ×0.7 si -19 dB, 1.0 si -23 dB).

### Étape 5 — Écrire `index.html`
Partir de `short-template/index.html` : garder le moteur, remplacer les `segments`, scènes
mots-clés, hook, effets, timings transitions/CTA/logo. Voir §4 et §5.

### Étape 6 — Mix audio → `footage.mp4`
Voir §7 et `scripts/mix.py`.

### Étape 7 — Rendre
```bash
cd short-XX
nohup caffeinate -i npx --yes hyperframes@0.6.112 render > renders/render.log 2>&1 & disown
until grep -qiE "Render complete|render failed" renders/render.log || ! pgrep -f "hyperframes.*render" >/dev/null; do sleep 6; done
```
> Sous Linux, retirer `caffeinate`. Un 90 s prend ~5-6 min.

### Étape 8 — Vérifier
```bash
ffmpeg -y -ss 41.8 -i renders/xxx.mp4 -frames:v 1 check_41.png -loglevel error
```
Contrôler : lisible, **PAS sur les visages**, non déformé, dans le cadre, calé sur la voix.

### Étape 9 — Livrer
```bash
cp renders/xxx.mp4 "VERSION FINALE SHORT/short <thème> <descripteur>.mp4"
```
Rappeler de **fermer/rouvrir** le fichier (cache du lecteur).

---

## 4. Moteur de composition
Points clés HyperFrames :
- Élément animé : `class="clip"` + `data-start` + `data-duration` + `data-track-index` + `data-hf-id` unique.
- **Une seule timeline GSAP en pause**, sur `window.__timelines["main"]`.
- Clips qui se chevauchent → **tracks différentes** (sinon `overlapping_clips_same_track`).
- Fin de scène = « hard kill » : `tl.set(sel,{opacity:0}, data-start+data-duration)` (sinon
  `gsap_exit_missing_hard_kill`).

Le code complet du moteur (structure HTML, constructeur de captions, transitions, Ken Burns,
mots-clés) est dans **`short-template/index.html`** — copier tel quel, ne toucher qu'au contenu.

### Constructeur de captions (résumé)
`segments = [{ s, e, text, hi:[...], fx }]` où `fx` ∈ `bounce | punch | split | slide-r`.
Contraintes : pas de ponctuation collée dans `text` ; les mots de `hi` doivent correspondre
**exactement** à un mot séparé par espace de `text`. Le surlignage accent balaie via
`background-size`. Chaque ligne finit par `tl.set(line,{opacity:0}, t0+slice)`.

### Transitions (blur + flash + mot)
`transitions = [{ t, word, acc, blur }]`. Sur chaque `t` : blur du `#stage`, flash `#flash`,
apparition du `#trans-word` (avec la partie `acc` en couleur accent). Swoosh audio ~0.35 s avant.

---

## 5. Catalogue des effets
> Dosage : quand la voix le justifie, ~1 fois chacun, bien calé, pas trop gros, **jamais sur les visages**.

| Voix | Effet | Notes |
|---|---|---|
| Accroche (début) | Hook barre de recherche qui tape la question | logo moteur + barre + curseur |
| Marque / produit / lieu | Compilation d'images (captures empilées + logo en coin) | nominatif |
| cash / argent / prix | Billets **détourés** (sans fond) qui tombent | SFX cash |
| contrat / document | Carte document | |
| Personne + ville | Carte + pin + photo | ou badge |
| Liste d'étapes | Checklist qui se coche | |
| Idée abstraite | Icône 3D (jauge, graphique, globe, valise…) | cohérent DA |
| Barrer une idée | Pastille barrée (trait rouge) | |

Squelette « compilation d'images » et « billets sans fond » : voir `short-template/index.html`
(sections commentées `#stack` et `#bills`).

---

## 6. Assets
- Icônes/illustrations 3D : style cohérent avec la DA, PNG.
- Captures/images : vraies captures ; marque tierce → logo officiel en coin.
- Détourer fond noir : `ffmpeg -i in.png -vf "colorkey=0x000000:0.32:0.28" out.png`.
- Détourer fond blanc sans trouer : flood-fill PIL depuis les 4 coins → alpha=0 sur la sentinelle.
- Vérifier transparence : composer sur fond magenta.
- Avatar carré : `ffmpeg -i photo.png -vf "crop=420:420:25:0,scale=400:400" avatar.png`.
- Musique : instrumental **très discret** (`sons/`). SFX : `swoosh1.wav`, `cash.wav`.

---

## 7. Mix audio
Réglages recommandés (ajustables par projet) :
```
VOICE_VOL=1.0  MUSIC_VOL=0.04  SWOOSH_VOL=0.18  CASH_VOL=0.20
amix normalize=0 → alimiter limit=0.97 ; jamais 2 SFX sur le même instant
```
Script prêt et paramétrable : **`scripts/mix.py`**.

> Correctif rapide (son sauté) sans re-rendre :
> `ffmpeg -i rendu.mp4 -i bon_audio.m4a -map 0:v -c:v copy -map 1:a -c:a aac -shortest -movflags +faststart out.mp4`

---

## 8. Règles de placement (critique)
- **Jamais sur les visages** : placer en haut (tiers haut) ou en bas.
- Pas trop gros ; bien calé sur le mot ; apparition/disparition propres ; chaque effet une fois.

---

## 9. Troubleshooting
| Problème | Cause | Solution |
|---|---|---|
| Rush/image introuvable | collé dans le chat / `@`-attaché | enregistrer le vrai fichier, télécharger en local |
| Aucun son | `<audio>` sur vidéo sans piste audio | pointer sur `footage.mp4` mixé, ou re-muxer (§7) |
| `overlapping_clips_same_track` | 2 clips même track/instant | `data-track-index` différents |
| `gsap_exit_missing_hard_kill` | pas de hard kill fin de scène | `tl.set(sel,{opacity:0}, start+duration)` |
| `missing_local_asset` | asset absent au lint | vérifier l'existence (souvent mix pas encore fait) |
| GSAP CDN « fetch failed » | pas de réseau | non bloquant (cache), le rendu marche |
| Ancienne version affichée | cache lecteur | fermer/rouvrir le fichier |
| Musique trop forte | MUSIC_VOL / SFX empilés | MUSIC_VOL=0.04, un SFX à la fois |
| Fond blanc sur image | PNG non détouré | détourer (flood-fill) |
| Co-branding non autorisé | risque légal | vraies captures + logo officiel |

---

## 10. Prompt de départ (à coller dans Claude Code)
Voir `GUIDE-DEBUTANT.md` Partie 6 pour la version « comment parler à l'assistant », et le bloc
prompt complet reste : lis `theme.js`, applique-le, suis le pipeline ci-dessus, effets synchronisés
à la voix (~1 fois chacun, jamais sur les visages), mix voix 1.0 / musique 0.04 / swoosh 0.18 /
cash 0.20, rends en détaché, vérifie des frames, livre dans `VERSION FINALE SHORT/`.
