#!/usr/bin/env python3
"""Génère le site d'archives Cinéziq à partir de data/*.json et templates/*.html.

Usage :
    python3 build.py            # régénère toutes les années + index.html
    python3 build.py 2019 2023  # régénère seulement ces années (+ index.html)

Entrées  : data/YYYY.json (2016-2026), templates/year.html, templates/index.html
Sorties  : site/YYYY.html (2016-2026), site/index.html
Non généré : site/img/** (images déjà converties).
Aucune dépendance hors bibliothèque standard.
"""
import json
import re
import sys
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA, TPL, SITE = ROOT / 'data', ROOT / 'templates', ROOT / 'site'
YEARS = list(range(2016, 2027))          # années générées, affichées dans la barre et l'index
# Site en construction : les pages demandent aux moteurs de recherche de ne pas les indexer.
# Passer à True le jour de l'ouverture, puis relancer build.py.
INDEXABLE = False
ROBOTS = '' if INDEXABLE else '<meta name="robots" content="noindex, nofollow">'
VN = {'ptg': 'Petit Théâtre de la Gare', 'cas': 'Cinéma Le Casino', 'cha': 'Chapiteau'}


def norm(s):
    """Minuscules, sans accents ni ponctuation : sert à rapprocher grille horaire et fiches."""
    s = unicodedata.normalize('NFD', s.lower())
    s = ''.join(c for c in s if unicodedata.category(c) != 'Mn')
    return re.sub(r'[^a-z0-9]', '', s)


YNAV_CSS = ('<style>.yrs{background:#0b0b0f;color:#fff}.yrs .s{display:flex;gap:2px;max-width:1240px;margin:0 auto;'
            'padding:0 max(5vw,16px);overflow-x:auto;scrollbar-width:none;align-items:center}.yrs .h{font:700 18px Antonio,sans-serif;'
            'text-decoration:none;padding:12px 14px 12px 0;flex:none;color:#f6b321}.yrs a.y{flex:none;padding:12px 10px;'
            'font:600 15px Barlow,sans-serif;text-decoration:none;opacity:.7;color:#fff}.yrs a.y:hover{opacity:1}'
            '.yrs a[aria-current]{opacity:1;box-shadow:inset 0 -3px 0 #f6b321}</style>')


def yearnav(cur):
    """Barre des années, de la plus récente (gauche) à la plus ancienne (droite)."""
    links = ''.join(f'<a class="y" href="{y}.html"{" aria-current=page" if y == cur else ""}>{y}</a>'
                    for y in sorted(YEARS, reverse=True))
    return (YNAV_CSS + '\n<nav class="yrs" aria-label="Éditions"><div class="s"><a class="h" href="index.html">'
            'Cinéziq · archives</a>' + links + '</div></nav><script>{const a=document.querySelector(".yrs [aria-current]");'
            'if(a){const s=a.parentElement;s.scrollLeft=a.offsetLeft-s.clientWidth/2+a.offsetWidth/2}}</script>')


def link_schedule(d):
    """Relie chaque ligne de la grille aux fiches (films / musique) qu'elle cite.

    Une ligne devient [heure, lieu, libellé, id_principal, [tous_les_ids]].
    Le titre complet normalisé OU sa partie avant ':' / ',' (si >= 5 caractères) doit apparaître
    dans le libellé normalisé. L'id principal est celui cité le plus tôt dans le libellé.
    """
    idx = []
    for f in d.get('films', []) + d.get('music', []):
        full = norm(f['t'])
        short = norm(re.split(r'[:,]', f['t'])[0])
        idx.append((full, short if len(short) >= 5 else full, f['id']))
    for day in d.get('days', []):
        for r in day['rows']:
            del r[3:]
            n = norm(r[2])
            hits = sorted((n.find(full) if full in n else n.find(short), i)
                          for full, short, i in idx if len(full) >= 4 and (full in n or short in n))
            r.append(hits[0][1] if hits else None)
            r.append([i for _, i in hits])
    # horaire d'une fiche déduit de la grille quand le programme papier ne l'indiquait pas
    for f in d.get('films', []) + d.get('music', []):
        if f.get('w'):
            continue
        ws = [f"{day['d']} · {r[0]} · {VN.get(r[1], r[1])}"
              for day in d.get('days', []) for r in day['rows'] if f['id'] in r[4]]
        if ws:
            f['w'] = ' / '.join(ws)


def summary(d):
    return dict(year=d['year'], edition=d.get('edition'), dates=d.get('dates'), lead=d.get('lead'),
                cover=d['cover'], accent=d['accent'], films=len(d.get('films', [])), music=len(d.get('music', [])),
                covid=bool(d.get('covid')), cc=any(f.get('b') == 'ciné-concert' for f in d.get('films', [])))


def build_year(y, tpl):
    d = json.loads((DATA / f'{y}.json').read_text(encoding='utf-8'))
    link_schedule(d)
    html = (tpl.replace('__ROBOTS__', ROBOTS).replace('__YEARNAV__', yearnav(y)).replace('__COVER__', d['cover'])
               .replace('__YEAR__', str(y)).replace('__ACC__', d['accent'])
               .replace('__DATA__', json.dumps(d, ensure_ascii=False).replace('</', '<\\/')))
    (SITE / f'{y}.html').write_text(html, encoding='utf-8')
    missing = [p for p in re.findall(r'img/\d{4}/[\w\-.]+\.(?:jpg|png)', html) if not (SITE / p).exists()]
    if missing:
        print(f'  ⚠ {y} : images introuvables {missing}')
    print(f'{y} : {len(d.get("films", []))} films, {len(d.get("music", []))} musique')
    return summary(d)


def main(argv):
    tpl = (TPL / 'year.html').read_text(encoding='utf-8')
    todo = [int(a) for a in argv] or YEARS
    for y in todo:
        build_year(y, tpl)
    # l'index a besoin du résumé de toutes les années
    sums = []
    for y in YEARS:
        d = json.loads((DATA / f'{y}.json').read_text(encoding='utf-8'))
        sums.append(summary(d))
    idx = (TPL / 'index.html').read_text(encoding='utf-8').replace('__ROBOTS__', ROBOTS).replace('__DATA__', json.dumps(sums, ensure_ascii=False))
    (SITE / 'index.html').write_text(idx, encoding='utf-8')
    print('index.html')


if __name__ == '__main__':
    main(sys.argv[1:])
