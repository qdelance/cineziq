#!/usr/bin/env python3
"""Vérifie, dans un vrai navigateur, que les filtres de films marchent sur chaque page.

Pour chaque année, les fiches affichées sont comparées aux fiches attendues d'après la grille
(build.link_schedule) : chaque bouton seul, puis chaque combinaison jour × lieu (une même séance doit
réunir les deux, les autres séances de la carte sont atténuées et le titre prend la
couleur du lieu retenu), re-clic qui désactive un bouton, « Tous », recherche sans résultat
et largeur de page.

Prérequis : pip install playwright && playwright install chromium
Usage     : python3 tools/check/test_filters.py            (toutes les années)
            python3 tools/check/test_filters.py 2019 2026
"""
import json
import sys
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
import build  # noqa: E402

years = [int(y) for y in sys.argv[1:]] or build.YEARS


def expected(y):
    """{libellé du bouton: ids des films attendus}, calculé comme le fait la page."""
    d = json.loads((build.DATA / f'{y}.json').read_text(encoding='utf-8'))
    build.link_schedule(d)
    films = [f['id'] for f in d.get('films', [])]
    exp = {}
    for day in d.get('days', []):
        lab = ' '.join(day['d'].split()[:2])
        for r in day['rows']:
            for fid in r[4]:
                if fid in films:
                    exp.setdefault(('d', lab), set()).add(fid)
                    exp.setdefault(('v', build.VN.get(r[1], r[1])), set()).add(fid)
                    exp.setdefault(('dv', lab, build.VN.get(r[1], r[1])), set()).add(fid)   # même séance
    return set(films), exp


ok = True
with sync_playwright() as p:
    b = p.chromium.launch()
    for y in years:
        films, exp = expected(y)
        pg = b.new_page(viewport={'width': 1280, 'height': 900})
        errs, fails = [], []
        pg.on('pageerror', lambda e: errs.append(str(e)))
        pg.goto((build.SITE / f'{y}.html').as_uri())
        pg.wait_for_timeout(300)
        shown = lambda: set(pg.evaluate(
            "[...document.querySelectorAll('.film')].filter(c=>c.offsetParent!==null).map(c=>c.id)"))
        chips = {c.inner_text(): c for c in pg.query_selector_all('.chip')}
        tous = chips.pop('Tous', None)
        kind = {lab: ('d' if c.get_attribute('data-f')[0] == 'd' else 'v') for lab, c in chips.items()}
        reset = lambda: tous and tous.click()

        # pour chaque carte visible : séances non atténuées, classe de couleur du titre
        cards_js = """[...document.querySelectorAll('.film')].filter(c=>c.offsetParent!==null).map(c=>({
            id:c.id, cls:['cas','ptg','oth'].find(k=>c.classList.contains(k))||'',
            on:[...c.querySelectorAll('ul.when li:not(.off)')].map(l=>[l.textContent,l.dataset.c]),
            n:c.querySelectorAll('ul.when li').length}))"""

        def check(what, want, day=None, venue=None):
            got = shown()
            if got != want:
                fails.append(f'{what} : en trop {sorted(got - want)}, manquants {sorted(want - got)}')
            for c in pg.evaluate(cards_js):
                if not c['n']:
                    continue
                on = c['on']
                bad = [t for t, _ in on if (day and not t.startswith(day + ' ')) or (venue and not t.endswith(' · ' + venue))]
                if not on or bad:
                    fails.append(f'{what} : {c["id"]} séances affichées {[t for t, _ in on]}')
                elif c['cls'] != on[0][1]:
                    fails.append(f'{what} : {c["id"]} titre couleur {c["cls"]} au lieu de {on[0][1]}')
                if not day and not venue and len(on) != c['n']:
                    fails.append(f'{what} : {c["id"]} séances atténuées sans filtre')

        check('Tous', films)
        days_ = [l for l in chips if kind[l] == 'd']
        venues = [l for l in chips if kind[l] == 'v']
        for lab in chips:                                   # chaque bouton seul
            reset(); chips[lab].click()
            check(lab, exp.get((kind[lab], lab), set()), **{('day' if kind[lab] == 'd' else 'venue'): lab})
            chips[lab].click()                              # re-cliquer désactive
            check(f'{lab} (désactivé)', films)
        for dl in days_:                                    # combinaisons jour × lieu
            for vl in venues:
                reset(); chips[dl].click(); chips[vl].click()
                check(f'{dl} + {vl}', exp.get(('dv', dl, vl), set()), dl, vl)
        if days_ and venues:                                # changer de jour garde le lieu
            reset(); chips[venues[0]].click(); chips[days_[0]].click(); chips[days_[-1]].click()
            check(f'{venues[0]} + {days_[0]} puis {days_[-1]}',
                  exp.get(('dv', days_[-1], venues[0]), set()), days_[-1], venues[0])
        reset()
        check('Tous après filtres', films)
        pg.fill('#q', 'zzzz-introuvable')
        if shown() or not pg.is_visible('#empty'):
            fails.append('recherche sans résultat')
        pg.fill('#q', '')
        check('recherche vidée', films)
        if pg.evaluate('document.documentElement.scrollWidth') > 1280:
            fails.append('débordement horizontal')
        good = not errs and not fails
        ok &= good
        print(('OK ' if good else 'ÉCHEC ') + str(y), f'{len(films)} films, {len(chips)} boutons')
        for f in fails + errs:
            print('   ', f)
    b.close()
sys.exit(0 if ok else 1)
