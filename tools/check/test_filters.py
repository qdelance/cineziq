#!/usr/bin/env python3
"""Vérifie, dans un vrai navigateur, que les filtres de films marchent sur chaque page.

Prérequis : pip install playwright && playwright install chromium
Usage     : python3 tools/check/test_filters.py            (toutes les années)
            python3 tools/check/test_filters.py 2019 2026
"""
import sys
from pathlib import Path
from playwright.sync_api import sync_playwright

SITE = Path(__file__).resolve().parents[2] / 'site'
years = sys.argv[1:] or [str(y) for y in range(2016, 2027)]
ok = True
with sync_playwright() as p:
    b = p.chromium.launch()
    for y in years:
        pg = b.new_page(viewport={'width': 1280, 'height': 900})
        errs = []
        pg.on('pageerror', lambda e: errs.append(str(e)))
        pg.goto((SITE / f'{y}.html').as_uri())
        pg.wait_for_timeout(300)
        visible = lambda: pg.evaluate("[...document.querySelectorAll('.film')].filter(c=>c.offsetParent!==null).length")
        total = visible()
        chips = pg.query_selector_all('.chip')
        res = []
        for c in chips[1:]:
            c.click(); res.append((c.inner_text(), visible()))
        if chips: chips[0].click()
        pg.fill('#q', 'zzzz-introuvable')
        empty_ok = visible() == 0 and pg.is_visible('#empty')
        pg.fill('#q', '')
        restored = visible() == total
        width_ok = pg.evaluate('document.documentElement.scrollWidth') <= 1280
        good = not errs and empty_ok and restored and width_ok and all(n <= total for _, n in res)
        ok &= good
        print(('OK ' if good else 'ÉCHEC ') + y, f'{total} films', res, errs or '')
    b.close()
sys.exit(0 if ok else 1)
