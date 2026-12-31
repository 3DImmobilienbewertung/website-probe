"""Umbau 2027: Seiten mit Formular im Kopfbereich.

Sichert, was beim Kuerzen nicht verloren gehen darf (Titel, Beschreibung,
Canonical, Firmendaten, Anker, Ortslinks) und was nicht hineindarf
(Aussagen zur eigenen Zertifizierung, veraenderte Kundenstimmen).
"""
import html
import json
import re
import subprocess
from pathlib import Path
from PIL import Image
from leads_pages import LEADS, NEW, REBUILT, THANKS

ROOT = Path(__file__).resolve().parents[1]
BASE = '76202de'  # letzter Stand vor dem Umbau
MAX_WORDS = {'index.html': 800, 'restnutzungsdauergutachten-hannover.html': 700}
ANCHORS = {'index.html': {'wertcheck', 'leistungen', 'region', 'ablauf', 'warum', 'team', 'bewertungen', 'videos', 'faq', 'kontakt', 'beispiele'}}


def old(path):
    # Vorschaubild beim Teilen von Links seit 29.12.2026 neu
    return subprocess.check_output(['git', 'show', f'{BASE}:{path}'], cwd=ROOT, text=True).replace('og-image-20261023.jpg', 'og-image-20261229b.jpg')

# 29.12.2026: Titel und Beschreibungen nach der Pruefung (Immobiliengutachter, Erbschaft ohne Finanzamt-Zusage)
KOPF = {
 'index.html': [('<title>Immobilienbewertung Hannover &amp; Region | 3D</title>', '<title>Immobilienbewertung Hannover | Immobiliengutachter vor Ort</title>'),
  ('Haus, Wohnung oder Grundstück in Hannover und der Region bewerten lassen. Persönliche Besichtigung, Kurzgutachten ab 490 €. Erstgespräch kostenlos.', 'Immobiliengutachter für Hannover und die Region: Haus, Wohnung oder Grundstück bewerten lassen. Besichtigung vor Ort, ab 490 €. Erstgespräch kostenlos.')],
 'immobilienbewertung-erbschaft.html': [('Immobilienbewertung Erbschaft Hannover | Wert fürs Finanzamt', 'Immobilienbewertung Erbschaft Hannover | Wert für alle Erben'),
  ('Verkehrswert für Finanzamt &amp; Erbengemeinschaft vom Sachverständigen für Immobilienbewertung. Kostenloses Erstgespräch.', 'neutraler Wert für alle Erben, Nachweis fürs Finanzamt möglich. Kostenloses Erstgespräch.'),
  ('– Verkehrswert für Finanzamt & Erbengemeinschaft', '– neutraler Wert für alle Erben')],
 'ueber-uns.html': [('Sachverst&auml;ndige aus dem Bauhandwerk | 3D', 'Nandino und Vito Donnarumma | 3D')],
}
def kopf_alt(name):
    s = old(name).replace('102 Google-Bewertungen', '103 Google-Bewertungen')
    for a, b in KOPF.get(name, []): s = s.replace(a, b)
    return s


def text(source):
    source = re.sub(r'<(script|style|svg)[^>]*>.*?</\1>', ' ', source, flags=re.S)
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', source)).replace('\xad', '')).strip()


def flat(value):
    return re.sub(r'\W', '', html.unescape(re.sub(r'<[^>]+>', '', value)).replace('\xad', '')).lower()


def head_values(source):
    get = lambda rx: re.findall(rx, source, re.S)
    return {
        'title': get(r'<title>(.*?)</title>'),
        'description': get(r'<meta name="description" content="([^"]*)"'),
        'robots': get(r'<meta name="robots" content="([^"]*)"'),
        'canonical': get(r'<link rel="canonical" href="([^"]*)"'),
        'og:url': get(r'<meta property="og:url" content="([^"]*)"'),
        'og:image': get(r'<meta property="og:image" content="([^"]*)"'),
        'bing': get(r'<meta name="msvalidate.01" content="([^"]*)"'),
    }


def entities(source):
    out = []
    for block in re.findall(r'<script type="application/ld\+json">(.*?)</script>', source, re.S):
        data = json.loads(block)
        out += data.get('@graph', [data]) if isinstance(data, dict) else data
    return out


old_home = old('index.html')
reviews = {flat(q) for q in re.findall(r'<div class="tcard.*?<p>(.*?)</p>', old_home, re.S)}
assert len(reviews) == 10

for name in sorted(LEADS):
    source = (ROOT / name).read_text()
    body = source[source.index('<body'):]
    visible = text(body)
    ids = re.findall(r'\sid="([^"]+)"', source)
    assert len(ids) == len(set(ids)), (name, 'doppelte ID')
    assert source.count('<h1') == 1, name
    assert '/assets/leads-2027.css?v=' in source and '/assets/leads-2027.js?v=' in source and '/assets/consent.js?v=' in source, name

    if name in REBUILT:
        assert head_values(source) == head_values(kopf_alt(name)), (name, 'Kopfdaten veraendert')
        business = lambda s: [e for e in entities(s) if e.get('name') == '3D Immobilienbewertung' and e.get('@type') != 'WebSite']
        assert business(source) == business(old(name)), (name, 'Firmendaten veraendert')
    if name in THANKS:
        assert 'content="noindex, follow"' in source and 'class="anfrage"' not in source
        assert name not in (ROOT / 'sitemap.xml').read_text()
        continue

    # Formular: im Kopfbereich und am Ende, eins von Telefon oder E-Mail genuegt
    hero = re.search(r'<section class="hero".*?</section>', source, re.S)[0]
    assert 'class="anfrage"' in hero, (name, 'Formular fehlt im Kopfbereich')
    assert source.count('<div class="anfrage"') == 2, name
    for form in re.findall(r'<form novalidate.*?</form>', source, re.S):
        fields = set(re.findall(r'<(?:input|textarea)[^>]* name="([^"]+)"', form))
        assert fields == {'ort', 'name', 'phone', 'email', 'message', 'website'}, (name, fields)
        for field_id in re.findall(r'<(?:input|textarea) id="([^"]+)"', form):
            assert f'for="{field_id}"' in form, (name, field_id, 'ohne Beschriftung')
        assert 'role="alert"' in form and '/datenschutz.html' in form

    # Fragen im Datenblock und auf der Seite sind dieselben
    faq = [e for e in entities(source) if e.get('@type') == 'FAQPage']
    assert len(faq) == 1 and 1 <= len(faq[0]['mainEntity']) <= 5, name
    shown = re.findall(r'<details><summary>(.*?)</summary><p>(.*?)</p></details>', source, re.S)
    assert [(flat(q['name']), flat(q['acceptedAnswer']['text'])) for q in faq[0]['mainEntity']] == [(flat(a), flat(b)) for a, b in shown], (name, 'FAQ')

    # Kundenstimmen woertlich
    for quote in re.findall(r'<blockquote>(.*?)</blockquote>', source, re.S):
        assert flat(quote) in reviews, (name, 'Zitat nicht woertlich', quote)

    # Laenge ohne Formular, Kopf- und Fusszeile
    main = re.sub(r'<form novalidate.*?</form>', ' ', re.search(r'<main.*?</main>', source, re.S)[0], flags=re.S)
    main = re.sub(r'<details class="orte">.*?</details>', ' ', main, flags=re.S)  # eingeklappte Ortsliste, nur Links
    main = re.sub(r'<nav .*?</nav>', ' ', main, flags=re.S)  # Linklisten am Seitenende
    words = len(text(main).split())
    assert words <= MAX_WORDS.get(name, 600), (name, words)

    # Aussagen
    for term in ('Ingenieurkammer', 'Bekannt aus', 'vereidigt', 'TÜV',
                 'Energieberatung', 'Energieeffizienz',  # 28.12.2026: vom Inhaber herausgenommen
                 'gerichtsfest', 'Gerichtsfest', 'vom Finanzamt anerkannt', 'wir sind zertifiziert', 'eingetragen'):
        assert term not in visible, (name, term)
    for sentence in re.split(r'(?<=[.?])\s', visible):
        if re.search(r'zertifiziert|öffentlich bestellt', sentence):
            assert re.search(r'im Team|Verlangt|verlangt|Muss der Gutachter', sentence), (name, sentence)
    # 30.12.2026 (Inhaber): kein Hinweis auf zugeschaltete Partner, der oeffentlich Bestellte gehoert zum Team
    assert not re.search(r'mit (?:\w+ ){0,3}Partnern|Partner mitwirkt', visible), (name, 'Partner')
    # 31.12.2026 (Inhaber): kein Nachsatz unter den Beispielen; der Hinweis steht in den Fragen
    assert 'Ergebnis des jeweiligen Gutachtens' not in visible, name
    if 'ohne Gutachten' in visible:
        assert re.search(r'[Dd]arüber entscheidet|entscheidet im Einzelfall|entscheidet in jedem Einzelfall', visible), name
    if '/assets/video/steuern.mp4' in source:
        assert 'Ob und wie viel Steuern Sie sparen, hängt von' in visible, (name, 'Hinweis zum Steuer-Video')
    assert 'kurzgutachten.mp4' not in source, (name, 'Video sagt Anerkennung zu')

    # Beispiele fuer Verkehrswertgutachten: nur Eckdaten, keine Betraege (Vorgabe Inhaber 28.12.2026)
    for case in re.findall(r'<article class="fall fall-wert.*?</article>', source, re.S):
        assert '€' not in case, (name, 'Betrag im Bewertungsbeispiel')

    # Medien
    for tag in re.findall(r'<img[^>]+>', source):
        attrs = dict(re.findall(r'([\w-]+)="([^"]*)"', tag))
        assert 'alt' in attrs and 'width' in attrs and 'height' in attrs, (name, tag)
        with Image.open(ROOT / attrs['src'].lstrip('/')) as image:
            assert not dict(image.getexif()), (name, attrs['src'], 'Metadaten')
            assert abs(image.width / image.height - int(attrs['width']) / int(attrs['height'])) < .02, (name, attrs['src'], image.size)
    for video in re.findall(r'data-src="([^"]+)"', source):
        assert (ROOT / video.lstrip('/')).stat().st_size < 5_000_000, video
        assert (ROOT / video.lstrip('/')).with_suffix('.webp').is_file(), video
    assert ANCHORS.get(name, {'anfrage', 'kontakt', 'faq'}) <= set(ids), (name, 'Anker')

# Alle Ortsseiten der frueheren Startseite bleiben von dort erreichbar
towns = lambda s: set(re.findall(r'href="(/immobilienbewertung-[a-z-]+\.html)"', s))
assert towns(old_home) <= towns((ROOT / 'index.html').read_text()), 'Ortslinks verloren'

# 29.12.2026: Geld-zurueck-Zusage auf Wunsch des Inhabers entfernt, auch in den Datenbloecken.
# Die Quote gilt nur fuer entschiedene Faelle und steht nie ohne Hinweis auf den Einzelfall.
for page in [*ROOT.glob('*.html'), *ROOT.glob('blog/*.html'), ROOT / 'llms.txt']:
    inhalt = re.sub(r'\s+', ' ', html.unescape(page.read_text()).replace('\xad', ''))
    assert not re.search(r'[Gg]eld[ -]zurück|erstatten wir', inhalt), (page.name, 'Geld-zurueck-Zusage')
    if re.search(r'100 % (unserer Gutachten )?anerkannt', inhalt):
        assert 'Das Finanzamt entscheidet in jedem Einzelfall neu.' in inhalt, (page.name, 'Hinweis zur Quote')
assert 'zu 100 % anerkannt' in text((ROOT / 'restnutzungsdauergutachten-hannover.html').read_text())

privacy = (ROOT / 'datenschutz.html').read_text()
consent = (ROOT / 'assets/consent.js').read_text()
for service in ('Meta', 'Google Ads'):
    assert service in privacy, (service, 'fehlt in der Datenschutzerklaerung')
assert 'Meta' in re.search(r"bannerHTML = (.*?)bannerCSS", consent, re.S)[1], 'Cookie-Hinweis nennt Meta nicht'
assert re.search(r"CONSENT_KEY = '([^']+)'", consent)[1] in privacy

# 28.12.2026: Verkehrswertgutachten nach Honorarliste, stumme Teamschleife statt Standbild
for page in [*ROOT.glob('*.html'), *ROOT.glob('blog/*.html'), ROOT / 'llms.txt']:
    assert not re.search(r'Preis nach (dem )?(Objekt|Haus)\b', page.read_text()), (page.name, 'Preis nach Honorarliste')
assert 'Festpreis' not in (ROOT / 'verkehrswertgutachten.html').read_text(), 'Verkehrswertgutachten ohne Festpreis'
loop = re.search(r'class="schleife" data-gross="([^"]+)" data-klein="([^"]+)"', (ROOT / 'index.html').read_text())
for clip, limit in zip(loop.groups(), (4_500_000, 2_000_000)):
    assert (ROOT / clip.lstrip('/')).stat().st_size < limit, (clip, 'zu gross')

# Befunde der Pruefung vom 28.12.2026
assert re.search(r"function loadGA\(\) \{.{0,160}getConsent\(\);\s*if \(!wahl \|\| !wahl\.analytics\) return;", consent, re.S), 'Google nur nach Einwilligung'
assert not re.search(r'^  loadGA\(\);', consent, re.M), 'loadGA darf nicht ungefragt laufen'
css = (ROOT / 'assets/leads-2027.css').read_text()
assert '.kopf nav' not in css, 'trifft auch die Liste im Handy-Menue und blendet sie aus'
script = (ROOT / 'assets/leads-2027.js').read_text()
assert "querySelector('[data-senden]')" in script, 'Rueckmeldung am sichtbaren Knopf'
for name in LEADS:
    source = (ROOT / name).read_text()
    assert 'Anerkannt vom Finanzamt' not in source, name
    assert 'data-cookies' in source, (name, 'Cookie-Einstellungen in der Fusszeile')
for page in [*ROOT.glob('*.html'), *ROOT.glob('blog/*.html'), *ROOT.glob('erklaervideo/*.html')]:
    assert not re.search(r'fonts\.(googleapis|gstatic)', page.read_text()), (page.name, 'Schriften von Google')

print(f'PASS: {len(LEADS)} Seiten: Kopfdaten, Firmendaten, Formular, FAQ, Zitate, Aussagen, Medien, Anker und Ortslinks')
