# Passation : site d'archives du festival Cinéziq (2016 → 2026)

> Document de reprise pour un humain ou pour Claude Code. Il décrit ce qui a été construit, comment le régénérer, les choix faits en route et ce qui reste à faire.
> État au 17 décembre 2026.

---

## 1. Objectif

L'association Cinéziq organise un festival cinéma et musique à Argelès-Gazost (65). Ses programmes papier n'existaient qu'en **PDF « image »** (exports Affinity, texte vectorisé, donc impossible à copier-coller).

Ce que le projet devait produire :

1. **Extraire** textes et images de ces PDF pour pouvoir les retravailler.
2. **Mettre en ligne** chaque programme sous forme de page web : programme jour par jour, fiches films, concerts, ciné-concert, textes (édito, mot du maire, éducation à l'image).
3. **Réunir toutes les éditions** dans un site d'archives cohérent, avec une page d'accueil et une barre de navigation entre les années.

La demande initiale portait sur le programme 2026. Les programmes 2016 à 2025 ont été ajoutés ensuite. 2021 est une année quasi annulée à cause du COVID : seule l'affiche d'un ciné-concert existe.

---

## 2. Arborescence du dépôt

```
cineziq-site/
├── HANDOFF.md              ← ce document
├── CLAUDE.md               ← consignes courtes pour Claude Code (renvoie ici)
├── .github/workflows/pages.yml  ← publication GitHub Pages (voir §10)
├── build.py                ← générateur (bibliothèque standard Python uniquement)
├── data/
│   └── 2016.json … 2026.json   ← SOURCE DE VÉRITÉ du contenu de chaque année
├── templates/
│   ├── year.html           ← gabarit commun des pages 2016-2026
│   └── index.html          ← gabarit de la page d'accueil (mur des couvertures)
├── site/                   ← CE QUI SE MET EN LIGNE (statique, aucun serveur requis)
│   ├── index.html          ← généré
│   ├── 2016.html … 2026.html   ← générés
│   └── img/2016/ … img/2026/   ← images déjà extraites et converties (JPEG RVB)
└── tools/
    ├── check/
    │   ├── test_filters.py ← test navigateur des filtres de films (Playwright)
    │   └── screenshot.py   ← capture pleine page pour contrôle visuel
    └── extraction/         ← HISTORIQUE : pipeline OCR qui a produit data/*.json
        ├── prep.sh, blocks.py, ocrblocks.py, sheets.py, look.py
        ├── lib.py, render.py, dump.py, imgs.py
        ├── s2016.py … s2025.py   ← un script de structuration par année
        └── 2026-standalone.html  ← copie de la page 2026 publiée seule (ancienne version écrite à la main)
```

**Règle d'or : on modifie `data/*.json` et `templates/*.html`, puis on lance `python3 build.py`.** On ne retouche pas `site/20XX.html` ni `site/index.html` à la main : ils sont écrasés à chaque génération.

---

## 3. Démarrage rapide

```bash
# régénérer tout le site (≈ 1 s, aucune dépendance externe)
python3 build.py

# régénérer une ou plusieurs années (l'index est toujours régénéré)
python3 build.py 2019 2023

# prévisualiser
cd site && python3 -m http.server 8000   # puis http://localhost:8000

# tester les filtres de films dans un vrai navigateur
pip install playwright && playwright install chromium
python3 tools/check/test_filters.py          # toutes les années
python3 tools/check/screenshot.py 2019 390   # capture mobile -> /tmp/cineziq-2019-390.png
```

Vérification faite lors de la passation : `build.py` régénère à l'identique les pages publiées. Seule différence, une clé `"w": null` absente au lieu d'être nulle (2019, *Viramundo*), sans effet sur l'affichage. `test_filters.py` passe sur les 11 années.

Pour faire tourner Playwright sur une machine nue (Debian/Ubuntu), il faut aussi les bibliothèques système de Chromium : `sudo python3 -m playwright install-deps chromium` (ou, à défaut, `libglib2.0-0t64 libnss3 libatk-bridge2.0-0t64 libgbm1 libasound2t64`…).

---

## 4. Modèle de données (`data/YYYY.json`)

```jsonc
{
  "year": 2019,
  "edition": "4ᵉ édition",
  "dates": "8, 9 et 10 février 2019",   // la page en tire « 8 · 9 · 10 » + « février 2019 » en orange
  "lead": "Pour sa quatrième édition…",  // chapeau du hero et de la carte d'accueil
  "covid": "…",                          // optionnel : encadré dans le hero + mention « Année COVID » à l'accueil
  "accent": "#c4601a",                   // couleur de l'année (carte d'accueil, frise ; peu utilisée dans la page)
  "cover": "img/2019/couverture.jpg",
  "days": [
    { "d": "Vendredi 8 février",         // 1er mot = jour (en gras), le reste en maigre ; les 2 premiers mots = libellé du bouton filtre
      "rows": [ ["19h", "cha", "Ouverture du festival avec Diéval and the Propultions"],
                ["20h30", "cas", "How to Talk to Girls at Parties"] ],
      "note": "Restauration sous le chapiteau au Petit Théâtre" }
  ],
  "films": [
    { "id": "quellemusiquetuparles",     // ancre HTML + nom de l'image ; NE PAS changer si l'image existe
      "t": "Quelle musique tu parles ?", // titre
      "m": "Documentaire réalisé par … (2018) · Durée : 1h20",  // méta (italique)
      "w": "sam 09 fév 11h00 …",         // optionnel : horaire tel qu'imprimé ; la carte n'affiche que si la fiche n'est dans aucune ligne de grille (sinon : une ligne par séance tirée de la grille)
      "p": "Résumé…" ,                   // chaîne OU tableau de paragraphes
      "n": "Accompagné par …",           // optionnel : note (rose italique)
      "c": "Musiciens : …",              // optionnel : distribution / musiciens (gras)
      "b": "ciné-concert",               // optionnel : badge ; « ciné-concert » est compté sur l'accueil
      "img": "img/2019/quellemusiquetuparles.jpg" }
  ],
  "music":  [ /* même schéma que films ; "w" sert de bandeau horaire en tête de carte */ ],
  "texts":  [ { "t": "Le mot du collectif Cinéziq", "p": ["§1", "§2"], "s": "signature (optionnelle)" } ],
  "extra_imgs": [ { "img": "img/2019/lepublicdufestival.jpg", "alt": "Le public du festival" } ],
  "contact": "13 route de l'Aubisque, 65400 Argelès-Gazost · …"
}
```

**Champs optionnels** (ajoutés pour reprendre la page 2026 dans le gabarit ; aucune autre année ne les utilise) :

| Champ | Où | Effet |
|---|---|---|
| `hero_lead` | racine | Chapeau du hero, à la place de `lead` (qui reste celui de la carte d'accueil). |
| `hero_bg` | racine | Image de fond du hero, nette (sans flou), réutilisée en fond des infos pratiques. Sinon : couverture floutée. |
| `sub` `{t, m, p}` | fiche film | Bloc « suivi de » (programme double, ex. *Mac Pat* + *Une guitare à la mer*). |
| `resa` `{t, p, mail}` | fiche film | Encadré orange « Réservation conseillée » avec lien mail. |
| `u`, `cr` | fiche musique | Site du groupe (lien), crédit photo. |
| `img`, `alt` | texte | Texte en 2 colonnes avec la photo à droite (édito 2026). |
| `items` `[{t, p}]` | texte | Sous-blocs en cartes, sur toute la largeur (éducation à l'image 2026). |
| `infos` `[{t, p, img?, alt?, icon?}]`, `partners` | racine | Section « Infos pratiques » (encadrés) + ligne des partenaires. `icon: true` = petite image flottante. |

Dans les paragraphes, `*texte*` donne de l'italique et `**texte**` du gras. Dans les `infos` et le champ `u`, les adresses mail, sites (`www.…`, `….fr/.com/.net/.org`) et numéros `0X XX XX XX XX` deviennent des liens.

**Codes de lieu** dans `rows[i][1]` :

| Code | Lieu | Couleur |
|---|---|---|
| `cas` | Cinéma Le Casino | `--cas` (orange) |
| `ptg` | Petit Théâtre de la Gare | `--ptg` (cyan) |
| `cha` | Chapiteau | `--cha` (violet) |
| texte libre | « Salle de la Terrasse », « Farfadets », « EVS La Gare »… | gris `--oth` |

Les sections vides (pas de `days`, de `music`…) sont retirées automatiquement de la page et du sous-menu.

---

## 5. Comment fonctionne la génération (extraits clés)

### 5.1 Relier la grille horaire aux fiches (`build.py`)

Le cœur du site. Chaque ligne de la grille est rapprochée des fiches qu'elle cite, ce qui donne les liens cliquables et les filtres jour/lieu. Une ligne peut citer plusieurs courts métrages.

```python
def link_schedule(d):
    idx = []
    for f in d.get('films', []) + d.get('music', []):
        full = norm(f['t'])                                  # titre sans accents ni ponctuation
        short = norm(re.split(r'[:,]', f['t'])[0])           # « Rumble : The Indians… » -> « rumble »
        idx.append((full, short if len(short) >= 5 else full, f['id']))
    for day in d.get('days', []):
        for r in day['rows']:
            del r[3:]
            n = norm(r[2])
            hits = sorted((n.find(full) if full in n else n.find(short), i)
                          for full, short, i in idx if len(full) >= 4 and (full in n or short in n))
            r.append(hits[0][1] if hits else None)   # r[3] : lien principal = fiche citée le plus tôt
            r.append([i for _, i in hits])           # r[4] : toutes les fiches citées (pour les filtres)
```

Conséquence pratique : **le libellé d'une ligne de grille doit contenir le titre de la fiche** (ou sa partie avant `:` / `,`) pour que le lien et les filtres marchent. Les accents, la casse et la ponctuation sont ignorés.

### 5.2 Filtres des films (`templates/year.html`)

Les boutons « jour » et « lieu » sont construits à partir des données. Ce sont **deux filtres indépendants et combinables** (un jour ET un lieu), plus la recherche texte (sans accents, mot par mot, dans titre, méta, résumé, notes). Re-cliquer un bouton actif le désactive ; « Tous » remet jour et lieu à zéro. Jour et lieu doivent correspondre à **une même séance**. Chaque carte affiche ses séances, une par ligne (`ul.when li`, avec `data-k` = jour et `data-v` = lieu), tirées de la grille : ce sont les mêmes données que celles des filtres. Quand un filtre est actif, les séances qui n'y correspondent pas sont atténuées (`.off`), et le titre prend la couleur du lieu de la première séance retenue.

```js
const hit=se.filter(li=>(cur.d==='all'||li.dataset.k===cur.d)&&(cur.v==='all'||li.dataset.v===cur.v));
se.forEach(li=>li.classList.toggle('off',!all&&!hit.includes(li)));
c.hidden=!((all||hit.length>0)&&words.every(w=>c.dataset.s.includes(w)));
```

⚠️ **Bugs corrigés le 17/12/2026, à ne pas réintroduire.** (1) Un seul filtre était actif à la fois : « Samedi » puis « Casino » donnait tous les films du Casino, tous jours confondus. (2) Une fois les filtres combinés, il faut les croiser **par séance** : sinon *Sherlock Junior* (vendredi au Casino, dimanche au PTG) sortait pour « dimanche + Casino ». (3) La carte doit montrer pourquoi elle est retenue : avant, *Sherlock Junior* filtré sur « Dimanche » ou « PTG » affichait d'abord sa séance du vendredi au Casino, avec un titre orange Casino. `test_filters.py` compare désormais les fiches affichées aux fiches attendues pour chaque bouton et chaque combinaison jour × lieu.

⚠️ **Autre bug corrigé.** Le filtre ne masquait rien, parce que `.film{display:flex}` l'emporte sur l'attribut `hidden` du navigateur. La règle suivante est indispensable, en tête de CSS :

```css
[hidden]{display:none!important}
```

### 5.3 Barre des années (`build.py → yearnav`)

L'ordre va de la plus récente (gauche) à la plus ancienne (droite). Sur mobile, un petit script recentre l'année courante. Pour ajouter une année, il suffit d'étendre `YEARS`.

```python
for y in sorted(YEARS, reverse=True)
```

Toutes les pages, 2026 comprise, reçoivent la barre à la génération : il n'y a plus de copie à tenir à jour.

### 5.4 Hero : découpage des dates

```js
const m=String(D.dates).match(/^(.*?)\s+([a-zéû]+\s+\d{4})$/i);
// "8, 9 et 10 février 2019" -> "8 · 9 · 10" + <b>février 2019</b>
```

Le format attendu est « jours mois année ». Pour 2021, « 26 et 27 juin 2021 » fonctionne aussi.

### 5.5 Superposition du hero (bug corrigé)

Le fond flouté (`filter: blur`) passait au-dessus de la couverture sur mobile. La correction consiste à poser `z-index:0` sur `.hero .bg` et `z-index:1` sur `.hero .txt` et `.hero .poster`.

---

## 6. Décisions prises (et pourquoi)

| # | Décision | Raison |
|---|---|---|
| D1 | **OCR** (Tesseract, français) plutôt que conversion « PDF texte » | Le texte des PDF est vectorisé, il n'y a donc aucune couche texte à récupérer. |
| D2 | Images extraites **telles qu'embarquées** (`pdfimages -png`), sans recadrer les pages | On garde la qualité d'origine. Les JPEG étaient en **CMJN avec décodage inversé** : `-j` les donne en négatif, `-png` les décode correctement. |
| D3 | Couverture = **rendu de la page 1** (pdftoppm), pas l'image embarquée | Le logo et les titres de couverture sont vectoriels et n'existent pas en image. |
| D4 | Site **100 % statique** : une page HTML par année, données JSON incluses dans la page, aucun framework | Hébergement trivial (n'importe quel serveur, Netlify, OVH…) et pages autonomes. |
| D5 | **Un gabarit unique** pour 2016-2026, calqué sur la page 2026 d'origine | Cohérence visuelle demandée : même hero, sous-menu, grille, cartes, bandeaux. |
| D6 | **2026 d'abord écrite à la main, puis migrée dans le gabarit** (P1, 17/12/2026) | Le premier livrable avait des sections sur mesure. Elles sont devenues des champs optionnels du gabarit (§4). Le ciné-concert *Sherlock Junior* et le court *Cinéziq insolite* sont désormais des fiches film, comme les autres années (l'ancienne ancre `#cine-concert` devient `#sherlock-junior`). Le titre *Joan Baez – I Am A Noise* est écrit avec « : » pour que la ligne de grille « Joan Baez, à voix haute » s'y relie. |
| D7 | Palette **par lieu** (Casino orange, PTG cyan, Chapiteau violet) identique pour toutes les années | Reprise du code couleur du programme 2026. La couleur propre à chaque année (`accent`) ne sert que sur l'accueil. |
| D8 | Polices Google **Antonio** (titres condensés, proche du lettrage des programmes) + **Barlow** (texte) | Proches de l'esprit des affiches. |
| D9 | **Fidélité au papier** par défaut, avec quelques corrections signalées (§7) | Ce sont des archives. On ne corrige que les erreurs manifestes. |
| D10 | 2021 traitée comme une **mini-page** (1 fiche, 2 dates) avec un encadré COVID | Seule une affiche existe pour cette année. |
| D11 | Les noms d'images sont des **slugs du titre** (`norm(titre)[:40]`), stockés dans `id` et `img` | Ancres stables. Si on renomme un titre, on garde l'`id` pour ne pas casser l'image et les liens. |

---

## 7. Écarts volontaires avec les programmes papier

- **2018 :** acteurs de *Free Dance* retirés de la fiche *Chavela Vargas* (copier-coller erroné dans le programme).
- **2019 :** fiche *Sametka* laissée sans résumé, car le programme y répète le texte du *Petit Paolo*.
- **2020 :** la séance d'avant-festival de *Wild Rose* est datée « jeudi 16 janvier » (le 16 janvier 2020 était un jeudi).
- **2024 :** *Inu-Oh* réattribué à Masaaki Yuasa (le programme indique Clio Barnard). Horaire de *Summertime* pris dans « En résumé » (samedi 3 février, 17h30) car la fiche indique « sam 11 fév 1h ».
- **2026 :** orthographes corrigées (Somerville, Oliver Laxe, Pablo Larraín). *Kneecap* laissé « France » comme imprimé, alors que c'est une production irlandaise et britannique.
- **Non repris :** encarts des annonceurs, bulletins d'adhésion (les conditions d'adhésion figurent dans les textes), logos des partenaires.

---

## 8. Points ouverts / plan de suite

Par ordre de priorité suggéré :

- [x] **P1 – Migrer 2026 dans le gabarit.** Fait : `data/2026.json`, champs optionnels du gabarit (§4), `YEARS = range(2016, 2027)`, `data/2026.meta.json` supprimé. Les pages 2016-2025 sont restées identiques au pixel près.
- [ ] **P2 – Relecture des textes OCR.** Il reste des coquilles (accents, noms propres, quelques mots collés). Le plus fiable serait de récupérer les fichiers sources (Affinity/InDesign/Word) auprès de la graphiste et de remplacer les résumés.
- [ ] **P3 – Images en meilleure définition.** Les photos embarquées font environ 470 à 1000 px de large. Elles suffisent pour des vignettes, mais restent justes en grand. Demander les originaux et les remplacer dans `site/img/YYYY/` sans changer les noms de fichiers.
- [ ] **P4 – Harmoniser les noms de lieux.** « Aux Farfadets » (2017) contre « Farfadets » (autres années). Un lieu en texte libre crée son propre bouton de filtre.
- [ ] **P5 – Fiches sans horaire.** *Viramundo* (2019, avant-festival) et *Alice au pays de Cinéziq* (2024, projeté avant le ciné-concert) ne sont dans aucune ligne de grille. Ils n'apparaissent donc qu'avec le filtre « Tous ». On peut ajouter une ligne à la grille ou les laisser ainsi.
- [ ] **P6 – Séances hors festival.** 2020 (jeudi 16 janvier, Cauterets) et 2023 (vendredi 3 février, Pierrefitte) ont une journée « avant-festival » dans la grille. Elle crée un bouton de jour supplémentaire. Il faudrait décider si on la garde dans la grille ou si on la passe en note.
- [ ] **P7 – Polices.** Elles sont chargées depuis Google Fonts. Pour le RGPD ou le hors-ligne, il faudrait les auto-héberger (`site/fonts/`) et remplacer les `<link>` dans les deux gabarits.
- [ ] **P8 – SEO / partage.** Préalable : passer `INDEXABLE = True` dans `build.py` (§10). Pas de `<meta name="description">` ni d'Open Graph. Il faudrait les ajouter au gabarit (titre, `lead`, `cover`). Un `sitemap.xml` est simple à générer dans `build.py`.
- [ ] **P9 – Accessibilité.** À faire : vérifier les contrastes du texte blanc sur les couleurs d'accent claires, et ajouter un lien d'évitement « Aller au contenu ».
- [ ] **P10 – Nouvelle édition (2027…).** Ajouter `data/2027.json`, déposer les images dans `site/img/2027/`, ajouter 2027 à `YEARS`, puis `python3 build.py`. Pour un programme en PDF image, voir §9.

---

## 9. Pipeline d'extraction (historique, `tools/extraction/`)

Ce pipeline a produit `data/*.json`. **Il n'est pas nécessaire pour faire évoluer le site.** Il est conservé pour mémoire ou pour un nouveau PDF. Les chemins `/home/claude/...` y sont en dur et doivent être adaptés.

Outils : `poppler-utils` (pdfimages, pdftoppm), `tesseract` + `tesseract-ocr-fra`, Python avec Pillow et PyMuPDF.

1. `prep.sh YYYY fichier.pdf` extrait les images (`pdfimages -png`), rend les pages en 250 dpi, lance l'OCR pleine page, puis produit des vignettes 90 dpi.
2. `blocks.py` relève la position de chaque image sur sa page (PyMuPDF) et la relie au numéro donné par `pdfimages -list`.
3. `ocrblocks.py` relance l'OCR uniquement sur **la zone de texte située sous chaque photo**, jusqu'à l'image suivante de la même colonne. On obtient ainsi un bloc « titre + méta + résumé » déjà associé à sa photo. C'est l'astuce qui a rendu l'association photo ↔ film automatique.
4. `lib.py` contient deux analyseurs de blocs : `parse` (mise en page 2016-2019) et `parseB` (2020-2025, avec lignes d'horaires « sam 22 fév 14h30 … »), ainsi que des fonctions de nettoyage (`clean`, `GFIX`).
5. `sYYYY.py` structure chaque année à la main. Les titres sont corrigés via une table image → titre, la grille horaire est recopiée en lisant les pages « en résumé », et les textes sont pris par `between(page, début, fin)` dans l'OCR pleine page. Chaque script contient une liste `fix=[(fautif, correct)]`.
6. `render.py` est l'ancien générateur. Il convertissait aussi les images, et `build.py` l'a remplacé.

---

## 10. Où sont les versions en ligne

### Publication GitHub Pages (`.github/workflows/pages.yml`)

À chaque push sur `main` (ou via « Run workflow » dans l'onglet Actions), le workflow :

1. lance `python3 build.py` (aucune dépendance à installer) ;
2. signale par un avertissement, sans bloquer, si les pages commitées dans `site/` n'étaient pas à jour (la version régénérée est celle publiée) ;
3. publie le dossier `site/` tel quel, sans Jekyll.

Réglage à faire une fois sur GitHub : **Settings → Pages → Source : « GitHub Actions »**. Le site est alors servi à `https://<compte>.github.io/<dépôt>/`. Tous les liens et images sont relatifs, donc rien à adapter, y compris avec un domaine personnalisé (à régler dans Settings → Pages).

On a gardé le dossier `site/` (plutôt que de le renommer en `docs/` pour le mode « Deploy from a branch ») : l'Action publie n'importe quel dossier et garantit que la version en ligne correspond à `data/` et `templates/`.

### Non-indexation pendant la construction

Tant que `INDEXABLE = False` dans `build.py`, chaque page porte `<meta name="robots" content="noindex, nofollow">` (marqueur `__ROBOTS__` dans les deux gabarits). **Le jour de l'ouverture** : passer `INDEXABLE = True`, lancer `python3 build.py`, commiter, puis demander l'indexation dans Google Search Console.

Pourquoi pas les autres moyens :
- un `robots.txt` serait ignoré : les moteurs ne le lisent qu'à la racine du domaine (`<compte>.github.io/robots.txt`), pas dans `/<dépôt>/`. Et il bloque l'exploration, pas l'indexation : une URL bloquée peut quand même apparaître dans Google si un autre site pointe vers elle ;
- GitHub Pages ne permet pas d'ajouter l'en-tête HTTP `X-Robots-Tag` ;
- un dépôt privé ne rend pas le site privé : sur les offres Free et Pro, le site Pages reste public (l'accès restreint n'existe que sur GitHub Enterprise Cloud).

Cette balise demande la non-indexation sans rien interdire : l'adresse du site reste accessible à qui la connaît.

### Versions de travail sur claude.ai

Les pages publiées sur claude.ai pendant le travail sont **privées** à leur propriétaire :

- Archives complètes : `https://claude.ai/artifact/GUq36a7iWZFVXQykhD91tx`
- Page 2026 seule : `https://claude.ai/artifact/Vwi13QKFteYdiPZDoL6ehs`

Ces deux pages ne sont plus à jour : elles datent d'avant la migration de 2026 dans le gabarit. La référence est désormais le dossier `site/`, publié par GitHub Pages.

---

## 11. Conventions pour la suite

- Encodage UTF-8 partout. Typographie française : espaces avant `: ; ! ?`, guillemets « », exposants `ᵉ`.
- Noms de fichiers : lettres, chiffres, `-` ou `_` uniquement.
- Avant chaque commit : `python3 build.py && python3 tools/check/test_filters.py`.
