#!/usr/bin/env python3
"""Capture pleine page d'une page du site (pour contrôle visuel).
Usage : python3 tools/check/screenshot.py 2019 [largeur=1280] -> /tmp/cineziq-2019-1280.png"""
import sys
from pathlib import Path
from playwright.sync_api import sync_playwright

SITE = Path(__file__).resolve().parents[2] / 'site'
y = sys.argv[1]; w = int(sys.argv[2]) if len(sys.argv) > 2 else 1280
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={'width': w, 'height': 900})
    pg.goto((SITE / f'{y}.html').as_uri()); pg.wait_for_timeout(400)
    pg.evaluate("document.querySelectorAll('img').forEach(i=>i.loading='eager')"); pg.wait_for_timeout(800)
    out = f'/tmp/cineziq-{y}-{w}.png'; pg.screenshot(path=out, full_page=True); print(out)
