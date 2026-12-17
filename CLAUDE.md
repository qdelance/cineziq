# Cinéziq – archives du festival (site statique)

Lis d'abord `HANDOFF.md` : objectif, modèle de données, décisions, points ouverts.

## Règles essentielles
- Le contenu se modifie dans `data/YYYY.json`, la mise en page dans `templates/year.html` et `templates/index.html`.
- Après modification : `python3 build.py` (ou `python3 build.py 2019`), puis `python3 tools/check/test_filters.py`.
- Ne pas éditer à la main `site/2016.html` … `site/2025.html` ni `site/index.html` : ils sont générés.
- Exception : `site/2026.html` est écrit à la main (sa migration dans le gabarit est le point ouvert P1).
- Garder la règle CSS `[hidden]{display:none!important}` : sans elle, les filtres de films ne masquent rien.
- Ne pas changer l'`id` d'une fiche : c'est le nom de son image et l'ancre des liens de la grille.
- Le libellé d'une ligne de grille doit contenir le titre de la fiche pour être relié (voir `link_schedule`).
- Langue du contenu et des messages : français.
