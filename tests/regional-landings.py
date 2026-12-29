"""Regression coverage for regional landing pages and guide-to-enquiry links."""
from pathlib import Path
from html.parser import HTMLParser
import json
import re

ROOT = Path(__file__).resolve().parents[1]

class Page(HTMLParser):
    def __init__(self, source):
        super().__init__()
        self.tags = []
        self.feed(source)
    def handle_starttag(self, tag, attrs):
        self.tags.append((tag, dict(attrs)))

home = (ROOT / 'index.html').read_text()
sitemap = (ROOT / 'sitemap.xml').read_text()
local_sections = []
for city, name in [('celle', 'Celle'), ('schwarmstedt', 'Schwarmstedt'), ('laatzen', 'Laatzen')]:
    path = f'immobilienbewertung-{city}.html'
    source = (ROOT / path).read_text().replace('&nbsp;', ' ')  # geschuetzte Leerzeichen vor dem Eurozeichen
    tags = Page(source).tags
    assert sum(t == 'h1' for t, _ in tags) == 1
    assert source.count('<div class="anfrage"') == 2  # Formular prueft leads-2027.py
    assert 'Kurzgutachten ab 490 €. Erstgespräch kostenlos.' in source
    assert 'keine zusätzliche Niederlassung' in source
    assert '103 Google-Bewertungen' in source
    assert f'href="/{path}"' in home and f'/{path}</loc>' in sitemap
    schemas = [json.loads(block) for block in re.findall(r'<script type="application/ld\+json">(.*?)</script>', source, re.S)]
    assert schemas
    local_sections.append(re.search(r'<section class="ab" id="lokale-bewertung">(.*?)</section>', source, re.S)[1])
assert len(set(local_sections)) == 3

bridges = []
for path in (ROOT / 'blog').glob('*.html'):
    source = path.read_text()
    if 'regional-bridge-actions' not in source:
        continue
    bridge = re.search(r'<div class="regional-bridge-actions">(.*?)</div>', source, re.S)[1]
    target = re.search(r'href="([^"]+)"', bridge)[1]
    assert (ROOT / (target.split('#')[0].lstrip('/') or 'index.html')).is_file(), target  # '/' = Startseite
    assert source.index('regional-bridge-actions') < source.index('<h2')
    assert 'noindex' not in source
    bridges.append(path.name)
# 8 Ratgeber aus dem September-Release, 4 Ortsratgeber vom 22.10. und 6 vom 25.10.2026
assert len(bridges) == 33, sorted(bridges)
for neu in ('haus-bewerten-langenhagen-flughafen-lage.html', 'immobilienbewertung-lindwedel-hope.html', 'baugrundstueck-bewerten-wedemark.html', 'haus-60er-70er-bewerten-altwarmbuechen.html', 'eigentumswohnung-bewerten-grossburgwedel.html', 'mehrfamilienhaus-bewerten-hannover-ertragswert.html'):
    assert neu in bridges, neu
for neu in ('altbauwohnung-bewerten-hannover.html','resthof-bewerten-schwarmstedt.html','fachwerkhaus-bewerten-isernhagen.html','doppelhaushaelfte-reihenhaus-bewerten-grossburgwedel.html'):
    assert neu in bridges, neu
print(f'PASS: 3 distinct regional landing pages, existing contact contract, real office, costs, sitemap, {len(bridges)} early guide-to-service links')
