# 🐣 Monter une vidéo courte de A à Z — le guide pour grand débutant

> Tu n'as **jamais fait de montage** ? Ni avec l'IA, ni tout court ? Parfait, ce guide est
> écrit exactement pour toi. On part de **zéro-zéro**. Pas de jargon sans explication, pas
> d'étape « magique ». Prends ton temps, lis dans l'ordre.

---

## Partie 0 — Les mots que tu vas croiser (lexique de survie)

Avant tout, voici les mots qu'on va utiliser. Reviens ici quand un mot te bloque.

- **Montage** : prendre une vidéo brute et l'« habiller » — couper, ajouter du texte, de la
  musique, des effets — pour la rendre agréable à regarder.
- **Rush** : la vidéo **brute**, celle qui sort direct de ton téléphone/caméra, avant montage.
- **Short / Reel / TikTok** : une vidéo **courte** (15 s à ~90 s) et **verticale** (plus haute
  que large, format téléphone). C'est ce qu'on fabrique ici.
- **9:16 / 1080×1920** : la **forme** de l'image. 9:16 = vertical. 1080×1920 = le nombre de
  points (pixels) en largeur × hauteur. C'est le standard des vidéos verticales.
- **fps** : « images par seconde ». 30 fps = 30 images chaque seconde. Plus c'est haut, plus
  c'est fluide. On reste à 30.
- **Caption** : un **sous-titre animé** (le texte qui apparaît en bas et « pop »). C'est LE truc
  qui rend les shorts modernes accrocheurs.
- **Effet** : une petite animation posée par-dessus la vidéo (une image qui tombe, un graphique,
  une carte…) au bon moment.
- **Transition** : le petit « moment » entre deux parties (flou + flash + un mot géant).
- **Transcription** : transformer la **voix** de la vidéo en **texte écrit**. Une IA (Whisper)
  écoute et écrit ce qui est dit, avec le **temps** de chaque mot.
- **Rendu (render)** : le moment où l'ordinateur **fabrique le fichier vidéo final** à partir de
  ton montage. Ça prend quelques minutes.
- **Terminal** : la fenêtre noire où on tape des commandes texte. Ça fait peur au début, mais on
  ne fait que **copier-coller** des lignes toutes prêtes.

---

## Partie 1 — C'est quoi « monter avec l'IA », en vrai ?

Il existe deux grandes façons de monter :

1. **Le montage classique** : tu ouvres un logiciel (CapCut, Premiere, DaVinci…), et tu déplaces
   toi-même chaque bout à la souris. Puissant, mais long à apprendre.

2. **Le montage assisté par IA** (ce qu'on fait ici) : tu **décris ce que tu veux**, et un
   assistant (Claude Code) **écrit le montage pour toi** sous forme de code, puis fabrique la
   vidéo. Toi tu diriges, l'IA exécute.

Dans notre méthode, le montage n'est **pas** une timeline qu'on tire à la souris : c'est une
**page web animée** (comme un mini site) que l'assistant écrit, et qu'un outil appelé
**HyperFrames** transforme en fichier `.mp4`.

> 🧠 Image mentale : ta vidéo brute est **le fond**. Par-dessus, on **colle des calques** :
> les sous-titres, une musique douce, une image qui apparaît quand tu prononces un mot précis.
> On empile, on synchronise avec la voix, et hop.

**Tu n'as pas besoin de savoir coder.** Ton rôle : fournir la vidéo, dire ce que tu veux,
regarder le résultat, demander des corrections. Le code, c'est le boulot de l'assistant.

---

## Partie 2 — Ce qu'il te faut installer (une seule fois)

Ne panique pas : c'est 4 outils, on les installe une fois pour toutes.

| Outil | À quoi ça sert | Comment l'avoir |
|---|---|---|
| **Node.js** | Faire tourner les outils | télécharger sur [nodejs.org](https://nodejs.org) (version 18+) |
| **ffmpeg** | Le couteau suisse de la vidéo (couper, redimensionner, son) | `brew install ffmpeg` (Mac) / `apt install ffmpeg` (Linux) |
| **Whisper** | L'IA qui transcrit la voix en texte | `pip3 install -U openai-whisper` |
| **Claude Code** | L'assistant qui monte pour toi | `npm install -g @anthropic-ai/claude-code` |

> Sur Mac, `brew` c'est **Homebrew** : si tu ne l'as pas, va sur [brew.sh](https://brew.sh) et
> colle la ligne d'installation. Une fois. C'est tout.

Ensuite, dans le dossier de ton projet, tu tapes juste :
```bash
claude
```
…et tu **discutes** avec l'assistant, en français, comme avec un humain.

**HyperFrames** (l'outil qui fabrique la vidéo) ne s'installe pas : on l'appelle à la demande.
Tu n'as rien à faire, l'assistant s'en occupe.

---

## Partie 3 — La recette complète, en 9 étapes

Voici tout le chemin, du rush à la vidéo prête à publier. Lis-le une fois en entier pour avoir
la vue d'ensemble. Ensuite, dans la vraie vie, tu diras simplement à l'assistant
« voilà mon rush, fais-moi un short », et **il fera ces étapes pour toi**.

### Étape 1 — Récupérer ton rush (le piège n°1 des débutants)
Ta vidéo doit être un **vrai fichier posé sur ton ordinateur** (par ex. dans `Téléchargements/`).

⚠️ **Le piège** : une vidéo/image que tu **colles dans le chat**, ou un fichier « attaché », **n'est
pas un vrai fichier** que l'assistant peut ouvrir. Il faut d'abord l'**enregistrer sur le disque**.
Si elle est sur iCloud/Google Drive, **télécharge-la en local** d'abord.

### Étape 2 — Mettre au bon format (vertical 1080×1920)
La plupart des vidéos sont soit **verticales** déjà (téléphone tenu droit), soit **horizontales**
(paysage). On veut du **vertical**. L'assistant s'en occupe avec `ffmpeg` :
- Si c'est déjà vertical → il **redimensionne** juste.
- Si c'est horizontal → il **recadre au centre** pour garder le sujet, puis redimensionne.

Toi, tu vérifies juste une chose sur l'aperçu : **le sujet est bien au milieu de l'image ?**

### Étape 3 — Transcrire la voix (Whisper écrit ce qui est dit)
L'IA écoute ta vidéo et écrit chaque mot **avec son horaire** (à la seconde près). C'est ça qui
permet de faire apparaître les sous-titres pile au bon moment.

⚠️ Whisper se trompe parfois sur des mots qui se ressemblent. **Relis toujours le texte** et
corrige les fautes. C'est 2 minutes, mais ça change tout.

### Étape 4 — Régler le volume de la voix
On veut une voix **claire et à un volume constant**. L'assistant mesure le niveau et l'ajuste.
Objectif : on **entend bien la voix**, la musique reste **très très discrète** derrière.

### Étape 5 — Fabriquer le montage (les sous-titres animés + les effets)
C'est le cœur. L'assistant écrit la « page animée » :
- les **captions** (sous-titres qui pop, avec les mots importants **surlignés**),
- les **transitions** entre les parties,
- les **effets** synchronisés à la voix (voir Partie 4).

Toi, tu diris ce que tu veux mettre en valeur : « surligne le mot GRATUIT », « quand je parle de
Paris, montre une carte ».

### Étape 6 — Mélanger le son (voix + musique + petits bruitages)
On assemble : ta **voix** (bien audible), une **musique de fond très discrète**, et quelques
**bruitages** (un « swoosh » sur les transitions, un « cha-ching » sur l'argent). Attention :
- la musique **ne doit jamais couvrir la voix**,
- on ne met **jamais deux bruitages en même temps**.

### Étape 7 — Fabriquer la vidéo (le rendu)
L'assistant lance le **rendu**. Pour un short de ~90 s, compte **5-6 minutes**. Pendant ce temps,
tu ne touches à rien, l'ordinateur travaille.

### Étape 8 — Vérifier (l'étape que les débutants oublient)
On **regarde des images** de la vidéo aux moments importants, et on vérifie :
- le sous-titre / l'effet est **lisible**,
- il n'est **PAS collé sur le visage** de la personne qui parle,
- l'image n'est **pas déformée** (écrasée/étirée),
- c'est **bien synchro** avec la voix.

Si un truc cloche, tu le dis, l'assistant corrige, on re-rend.

### Étape 9 — Livrer
On range la vidéo finale dans le dossier `VERSION FINALE SHORT/` avec un **nom clair**.
Dernier réflexe : si tu rouvres le fichier et vois « l'ancienne version », **ferme complètement
le lecteur et rouvre** — c'est juste le cache du lecteur.

---

## Partie 4 — La boîte à effets (quoi mettre, et quand)

Voici les effets « prêts à l'emploi ». La règle d'or : **un effet quand la voix le justifie**,
**pas trop souvent** (chaque effet ~1 fois), **jamais sur le visage**, **jamais trop gros**.

| Quand tu dis dans la vidéo… | Effet à mettre |
|---|---|
| Une question d'accroche au début | Une **barre de recherche** qui « tape » ta question |
| Le nom d'une marque / un lieu / un produit | Une **pile d'images** (captures) qui apparaît |
| « argent », « prix », « cash » | Des **billets** qui tombent |
| « contrat », « document » | Une **carte document** |
| Une personne + sa ville | Une **carte avec un point** sur la ville |
| Une liste d'étapes | Une **checklist** qui se coche |
| Une idée abstraite (risque, croissance, voyage…) | Une **petite icône 3D** (jauge, graphique, globe…) |
| Tu veux barrer une idée fausse | Un **badge barré** d'un trait rouge |

> Tu n'as pas besoin de retenir ça par cœur. Tu décris ton intention (« là je parle de Paris »),
> l'assistant choisit l'effet et le place proprement.

---

## Partie 5 — Le « thème » : garde le même style partout

Pour que **toutes tes vidéos se ressemblent** (c'est ce qui fait pro), on fixe un **thème** :
tes couleurs, ta police, ton logo. C'est écrit **une seule fois** dans le fichier `theme.js`
(fourni dans `short-template/`). Tu l'ouvres, tu mets **tes** couleurs, et c'est réglé pour
toujours.

Exemple (tu changes juste les valeurs entre guillemets) :
```js
window.THEME = {
  colors: {
    accent: "#ff500d",   // ta couleur principale (surlignage, cadres)
    dark:   "#182745",   // fond des pastilles
    white:  "#ffffff",
    cream:  "#F7F5F0",   // fond clair de la fin (outro logo)
  },
  font: "Montserrat",     // ta police
  logo: "assets/logo.png" // ton logo (ou null si tu n'en as pas)
};
```

> 🔑 **La règle** : sur un même projet/compte, on **ne change plus** le thème. Nouveau projet →
> nouveau `theme.js`. C'est ça qui donne une identité reconnaissable.

---

## Partie 6 — Comment tu parles à l'assistant (exemples concrets)

Tu n'écris pas de code. Tu écris en français, comme ça :

- 🗣️ *« Voici mon rush (il est dans Téléchargements, il s'appelle interview.mp4). Fais-moi un short
  vertical de ce clip, avec des sous-titres animés dans mon thème. »*
- 🗣️ *« Surligne les mots "gratuit" et "aujourd'hui". »*
- 🗣️ *« À 12 secondes je parle de Lyon : mets une carte avec un point sur Lyon. »*
- 🗣️ *« Le sous-titre est sur mon visage à 8 secondes, remonte-le. »*
- 🗣️ *« La musique est trop forte, baisse-la. »*
- 🗣️ *« C'est bon, livre la version finale. »*

L'assistant fait, montre, corrige. **Tu es le réalisateur, lui le monteur.**

---

## Partie 7 — Les galères classiques (et comment s'en sortir)

| Ce que tu vois | Pourquoi | La solution |
|---|---|---|
| « Fichier introuvable » | Tu as **collé** l'image dans le chat au lieu de l'enregistrer | Enregistre le vrai fichier sur le disque, puis redonne son emplacement |
| **Aucun son** dans la vidéo finale | Le montage pointe sur une vidéo **sans piste audio** | Dis-le à l'assistant, il re-mixe le son |
| L'image est **déformée** | Mauvais recadrage | Demande de **garder les proportions** |
| Le lecteur montre **l'ancienne version** | Cache du lecteur | **Ferme complètement** et rouvre le fichier |
| La musique **couvre la voix** | Volume musique trop haut | « Baisse la musique, elle doit être très discrète » |
| Un effet est **sur le visage** | Mauvais placement | « Déplace l'effet en haut / en bas, pas sur la tête » |

---

## Partie 8 — Le petit mot de la fin

- Tu **n'as pas besoin d'être technique**. Tu as besoin de savoir **ce que tu veux montrer**.
- Commence **petit** : un short de 20 s, juste avec des sous-titres. Ajoute des effets après.
- **Vérifie toujours** avant de publier (Partie 3, étape 8).
- Garde le **même thème** partout : c'est le secret d'un rendu « pro ».

Et si tu bloques sur un mot ou une étape : **demande à l'assistant de te réexpliquer simplement.**
Il est là pour ça. 🐰

---

*Fichiers utiles fournis dans ce dépôt :*
- `short-template/` : un dossier de départ à **copier** pour chaque nouvelle vidéo.
- `scripts/` : les petits programmes (transcription, recadrage, mixage son) que l'assistant utilise.
- `docs/GUIDE-TECHNIQUE.md` : la version détaillée **pour l'assistant** (le « comment » exact).
