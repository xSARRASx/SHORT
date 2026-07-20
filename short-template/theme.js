/* ============================================================================
   theme.js — LE thème de ton projet (couleurs, police, réglages captions, logo)
   ----------------------------------------------------------------------------
   C'est le SEUL fichier à changer d'un projet à l'autre. Le moteur (index.html)
   lit ces valeurs et les applique partout. Garde le même thème sur tout un
   projet pour un rendu cohérent / "pro".

   Débutant ? Change juste les valeurs entre guillemets. Ne touche pas au reste.
   ========================================================================== */
window.THEME = {
  colors: {
    accent:   "#ff500d",  // couleur d'accent principale (surlignage, cadres, mot géant)
    dark:     "#182745",  // fond des pastilles / cartes
    darkDeep: "#0f1b30",  // variante foncée
    white:    "#ffffff",
    blue:     "#2086c8",
    cream:    "#F7F5F0",  // fond clair de l'outro logo
    warn:     "#e23b3b",  // rouge (barrer une idée)
  },
  font: "Montserrat",     // police (poids 900 / extra-bold partout)
  caption: {
    size:   52,           // taille des sous-titres (px)
    bottom: 230,          // distance depuis le bas (px)
    chunk:  4,            // nombre de mots par ligne de sous-titre
  },
  logo: "assets/logo.png",  // chemin du logo pour l'outro (ou null si pas de logo)
};

/* --- Injection des variables CSS (ne pas modifier) --- */
(function applyTheme() {
  var t = window.THEME, c = t.colors, r = document.documentElement.style;
  r.setProperty("--accent", c.accent);
  r.setProperty("--dark", c.dark);
  r.setProperty("--dark-deep", c.darkDeep);
  r.setProperty("--white", c.white);
  r.setProperty("--blue", c.blue);
  r.setProperty("--cream", c.cream);
  r.setProperty("--warn", c.warn);
  r.setProperty("--font", t.font);
  r.setProperty("--cap-size", t.caption.size + "px");
  r.setProperty("--cap-bottom", t.caption.bottom + "px");
})();
