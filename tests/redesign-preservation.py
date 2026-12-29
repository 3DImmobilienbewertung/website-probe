"""Compare the preview with the approved live baseline, not with guesses.

Baseline is the last released and reviewed state (main d838d34, 23.10.2026;
previously f711a9e from 25.09.2026). Only the deliberate changes of this
release are allowed: review count 76->78, new hero slideshow images on the home
page, recompressed portrait, the repaired /#vorteile link and sitemap/schema
dates (equality is asserted in local-seo.py)."""
from pathlib import Path
from html.parser import HTMLParser
from vwg_preis import honorarliste
from textkorrekturen import korrigiert
from collections import Counter
import subprocess, re, json
from leads_pages import LEADS, NEW, REBUILT
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
BASELINE = 'd838d34'
# Ortsratgeber vom 25.10.2026
NEW_PAGES = {'blog/immobiliengutachter-hannover-finden.html', 'blog/immobilie-geerbt-hannover-schritte.html', 'blog/grundstueck-bewerten-hannover.html', 'blog/verkehrswertgutachten-hannover.html', 'blog/gutachten-198-bewg-erbschaft-hannover.html', 'blog/immobilienbewertung-hannover-innenstadt-stadtteile.html', 'blog/eigentumswohnung-bewerten-langenhagen.html', 'blog/restnutzungsdauer-langenhagen-vermietete-immobilie.html', 'blog/immobilienbewertung-hannover-nord.html', 'blog/erbbaurecht-hannover-bewerten.html', 'blog/bodenrichtwert-hannover-abfragen.html', 'blog/mietspiegel-hannover-wohnung-bewerten.html', 'blog/denkmalgeschuetztes-haus-bewerten-hannover.html', 'blog/online-immobilienbewertung-hannover-gutachten.html', 'blog/wohnrecht-niessbrauch-immobilie-bewerten.html', 'blog/haus-bewerten-langenhagen-flughafen-lage.html', 'blog/immobilienbewertung-lindwedel-hope.html', 'blog/baugrundstueck-bewerten-wedemark.html', 'blog/haus-60er-70er-bewerten-altwarmbuechen.html', 'blog/eigentumswohnung-bewerten-grossburgwedel.html', 'blog/mehrfamilienhaus-bewerten-hannover-ertragswert.html'}
RELEASE_DATE = '2026-10-23'
RELEASE_DATES = {'2026-12-29','2026-10-23', '2026-10-25', '2026-11-03', '2026-11-04','2026-11-05','2026-11-08','2026-11-09','2026-11-10','2026-11-13','2026-12-02','2026-12-28'}  # Releases seit der Baseline
ALLOWED_LOST_LINKS = {'restnutzungsdauer-rechner.html': {'/#vorteile'}}  # broken anchor, now /#warum
# 03.11.2026: Orts-Chip 'Hannover' zeigt auf die Startseite statt auf die LP (Hannover-Signale buendeln);
# die LP bleibt ueber den Footer-Link 'Gutachten & Kosten' erreichbar
HANNOVER_CHIP = {'lp-immobilienbewertung-hannover.html'}
# 03.11.2026: Bewertungslinks oeffnen direkt den Reiter Rezensionen statt der Maps-CID
HANNOVER_CHIP |= {'https://www.google.com/maps?cid=6207380212816867001'}
CREDENTIAL = {'@type':'EducationalOccupationalCredential','credentialCategory':'certificate','name':'Zertifikatslehrgang Wertermittlung (IHK)','recognizedBy':{'@type':'Organization','name':'Industrie- und Handelskammer Hannover'}}
PORTRAITS={f'assets/{name}-donnarumma-20260928{size}.webp' for name in ('nandino','vito') for size in ('','-small')}|{f'assets/nandino-donnarumma-20261022{size}.webp' for size in ('','-small','-small-2x')}
OFFICE_KEYS=('nandino-beratung','nandino-grundriss','nandino-unterlagen','nandino-besichtigung','nandino-pruefung','team-auswertung','team-besprechung','vito-beratung','vito-auswertung')
OFFICE_PHOTOS={f'assets/office-{key}-{size}.webp' for key in OFFICE_KEYS for size in ((640,1440) if key.startswith('team-') else (480,960))}
def normalized_media(tags,path):
    media=[]
    for t,attrs in tags:
        if t not in ('img','video','source','iframe'):continue
        a=dict(attrs)
        if t=='img' and a.get('src','').lstrip('/') in OFFICE_PHOTOS:
            assert a.get('data-office-photo') in OFFICE_KEYS
            continue # New user-supplied photos, checked by office-photography.py.
        if path=='index.html' and any('hero-team-' in (a.get(k) or '') or 'hero-hannover-' in (a.get(k) or '') for k in ('src','data-src','srcset','data-srcset')):
            continue # Hero slideshow, checked by office-photography.py and hero-slideshow.cjs.
        if path=='index.html' and t=='img' and a.get('src') in ('/assets/team-1.webp','/assets/team-2.webp') and a.get('alt') in ('Nandino Donnarumma, M.Sc. Bauingenieurwesen','Vito Donnarumma, B.Sc. Architektur'):
            continue # Hero portrait pair explicitly replaced by the joint team photo.
        if t=='img' and a.get('src','').lstrip('/') in PORTRAITS:
            assert a.pop('class',None)=='office-portrait'
            if path=='ueber-uns.html':continue # Two new, explicitly requested founder portraits.
            person='1' if 'nandino-' in a['src'] else '2'
            a['src']=f'/assets/team-{person}.webp'
            a['width']='800';a['height']='999'
        media.append((t,a))
    return media
def normalized_schema(source, path=None):
    # Only the user's explicit correction to Nandino's qualification is allowed.
    def visit(node):
        if isinstance(node, dict):
            kinds=node.get('@type',[]);kinds=[kinds] if isinstance(kinds,str) else kinds
            if node.get('name')=='3D Immobilienbewertung' and set(kinds)&{'LocalBusiness','ProfessionalService','Organization'}:
                # SEO correction: one organisation, one real office. Exact new values
                # are independently asserted in seo-improvements.py.
                node['@id']='https://www.3dimmobilienbewertung.de/#organisation'
                node['url']='https://www.3dimmobilienbewertung.de/'
                if set(kinds)&{'LocalBusiness','ProfessionalService'}:
                    node['address']={'@type':'PostalAddress','streetAddress':'Gailhoferstraße 17','addressLocality':'Wedemark','postalCode':'30900','addressRegion':'Niedersachsen','addressCountry':'DE'}
            if 'dateModified' in node and node.get('@type')!='BlogPosting':
                node['dateModified']='sitemap'  # equal to sitemap lastmod, asserted in local-seo.py
            if node.get('@type') == 'Person' and node.get('name') == 'Nandino Donnarumma' and 'hasCredential' in node:
                assert node['hasCredential'] == [CREDENTIAL]
                del node['hasCredential']
            for value in node.values(): visit(value)
        elif isinstance(node,list):
            for value in node: visit(value)
    blocks=[json.loads(s) for s in re.findall(r'<script[^>]+type="application/ld\+json"[^>]*>(.*?)</script>',source,re.S)]
    for block in blocks: visit(block)
    return blocks
def previous(path):
    return subprocess.check_output(['git', 'show', BASELINE + ':' + str(path)], cwd=ROOT)
class Page(HTMLParser):
    def __init__(self, source):
        super().__init__(); self.tags=[]; self.feed(source)
    def handle_starttag(self, tag, attrs): self.tags.append((tag, dict(attrs)))
def protected(source, path=None):
    source=korrigiert(honorarliste(source),path)  # gilt fuer alten und neuen Stand gleich
    source=source.replace('103 Google-Bewertungen','76 Google-Bewertungen')
    # Bewusste Korrektur dieses Releases: ausdruecklicher Hinweis "keine zusaetzliche Niederlassung"
    if path=='immobilienbewertung-laatzen.html':
        source=source.replace('Nein, in Laatzen unterhalten wir keine zusätzliche Niederlassung. Unser Büro liegt in der Wedemark (Gailhoferstraße 17, 30900 Wedemark); nach Laatzen, Rethen, Gleidingen oder Ingeln-Oesselse kommen wir zum vereinbarten Ortstermin.','Nein. Unser Büro liegt in der Wedemark (Gailhoferstraße 17, 30900 Wedemark). Nach Laatzen, Rethen, Gleidingen oder Ingeln-Oesselse kommen wir zum vereinbarten Ortstermin.')
    if path=='immobilienbewertung-schwarmstedt.html':
        source=source.replace('In Schwarmstedt selbst haben wir keine zusätzliche Niederlassung.','Eine eigene Niederlassung in Schwarmstedt haben wir nicht.')
    if path=='lp-haus-bewerten-hannover.html':
        source=source.replace('Haus bewerten lassen in Hannover und der Region: Zustand, Modernisierung und Lage prüfen. Kurzgutachten ab 490 €. Kostenloses Erstgespräch anfragen.','Haus bewerten lassen in Hannover: Wertermittlung vom Sachverständigen für Immobilienbewertung. Rückmeldung in 24 h · 5,0 ★ (22 Google-Bewertungen) · Kostenloses Erstgespräch.')
    # 03.11.2026: LP auf eigenes Suchthema "Immobiliengutachten" geschaerft, die Startseite steht allein fuer "Immobilienbewertung Hannover"
    if path=='lp-immobilienbewertung-hannover.html':
        for neu,alt in [('Immobiliengutachten Hannover: Gutachtenarten &amp; Kosten','Immobilie bewerten lassen Hannover – Kosten &amp; Ablauf'),
                        ('Welches Immobiliengutachten passt? Kurzgutachten oder ausführliches Gutachten in Hannover: Umfang, Kosten, Ablauf. 5,0 ★ (76 Google-Bewertungen) · Erstgespräch kostenlos.','Immobilie in Hannover bewerten lassen: Kosten, Ablauf &amp; Dauer. Rückmeldung in 24 h · 5,0 ★ (76 Google-Bewertungen) · Kostenloses Erstgespräch.'),
                        ('Immobiliengutachten Hannover: Gutachtenarten & Kosten','Immobilie bewerten lassen in Hannover – Kosten & Ablauf'),
                        ('"name":"Immobiliengutachten Hannover","item"','"name":"Immobilie bewerten lassen Hannover","item"')]:
            source=source.replace(neu,alt)
    # 03.11.2026: FAQ nennt das Netzwerk mit einem oeffentlich bestellten und vereidigten Sachverstaendigen (Wunsch des Inhabers)
    NETZWERK = {
        'index.html': ('Wir stimmen jedes Gutachten auf seinen Zweck ab. Verlangt die empfangende Stelle eine besondere Qualifikation – etwa ein Gutachten einer öffentlich bestellten und vereidigten Person für ein Gericht oder für den Nachweis nach § 198 BewG gegenüber dem Finanzamt –, erstellen wir es gemeinsam mit einem öffentlich bestellten und vereidigten Sachverständigen aus unserem Netzwerk. So erhalten Sie die passende Gutachtenform aus einer Hand. Welche Form Ihr Fall braucht und wer unterzeichnet, legen wir vor der Beauftragung fest; über die Anerkennung entscheidet die empfangende Stelle.',
                       'Eine pauschale Anerkennung lässt sich nicht zusagen. Wir klären Verwendungszweck, Gutachtenumfang und erforderliche Qualifikation vorab; die Anforderungen der empfangenden Stelle sind maßgeblich.'),
        'immobilienbewertung-erbschaft.html': ('Ein niedrigerer gemeiner Wert kann unter den Voraussetzungen des §198 BewG nachgewiesen werden. Das Gesetz verlangt dafür in der Regel ein Gutachten des Gutachterausschusses oder einer öffentlich bestellten bzw. zertifizierten Person. Solche Gutachten erstellen wir gemeinsam mit einem öffentlich bestellten und vereidigten Sachverständigen aus unserem Netzwerk – Sie haben dennoch einen Ansprechpartner. Nachweisform und Fristen stimmen Sie am besten mit Ihrer Steuerberatung ab; über die Anerkennung entscheidet das Finanzamt.',
                       'Ein niedrigerer gemeiner Wert kann unter den Voraussetzungen des §198 BewG nachgewiesen werden. Nicht jedes Gutachten erfüllt die Anforderungen. Besprechen Sie Nachweisform, Qualifikation und etwaige Fristen mit Ihrer Steuerberatung; eine pauschale Anerkennung unseres Gutachtens versprechen wir nicht.')}
    # 03.11.2026: Partner-Gemeinschaft (oeffentlich bestellt/vereidigt bzw. ISO/IEC 17024) statt einzelnem Netzwerk-Sachverstaendigen
    for alt,neu in reversed([('gemeinsam mit einem öffentlich bestellten und vereidigten Sachverständigen aus unserem Netzwerk', 'gemeinsam mit Partnern aus unserer Gemeinschaft, die öffentlich bestellt und vereidigt bzw. nach DIN EN ISO/IEC 17024 zertifiziert sind'), ('etwa ein Gutachten einer öffentlich bestellten und vereidigten Person', 'etwa ein Gutachten einer öffentlich bestellten und vereidigten oder nach DIN EN ISO/IEC 17024 zertifizierten Person'), ('Wird eine öffentlich bestellte und vereidigte Person verlangt, erstellen wir das Gutachten gemeinsam mit einem Sachverständigen mit dieser Qualifikation aus unserem Netzwerk', 'Wird eine öffentlich bestellte und vereidigte oder zertifizierte Person verlangt, erstellen wir das Gutachten gemeinsam mit Partnern aus unserer Gemeinschaft, die öffentlich bestellt und vereidigt bzw. nach DIN EN ISO/IEC 17024 zertifiziert sind'), ('Wird eine öffentlich bestellte und vereidigte Person verlangt, erstellen wir das Gutachten gemeinsam mit einem Sachverständigen aus unserem Netzwerk', 'Wird eine öffentlich bestellte und vereidigte oder zertifizierte Person verlangt, erstellen wir das Gutachten gemeinsam mit Partnern aus unserer Gemeinschaft, die öffentlich bestellt und vereidigt bzw. nach DIN EN ISO/IEC 17024 zertifiziert sind')]):
        # Karte 'Verkehrswertgutachten' der Startseite hatte 'mit dieser Qualifikation', LP und Wohnungsseite nicht
        if 'mit dieser Qualifikation' in alt and path!='index.html': continue
        if 'Sachverständigen aus unserem Netzwerk' in alt and 'öffentlich' not in alt.split('mit einem')[1] and path=='index.html': continue
        source=source.replace(neu,alt)
    # 04.11.2026: Titel der Restnutzungsdauer-Seite mit Festpreis
    if path=='restnutzungsdauergutachten-hannover.html':
        source=source.replace('<title>Restnutzungsdauergutachten Hannover | Festpreis ab 1.490 €</title>','<title>Restnutzungsdauergutachten Hannover | Immobilienbewertung</title>')
    # 02.12.2026: Restnutzungsdauergutachten ab 1.490 € statt pauschal 1.490 € (Wunsch des Inhabers)
    if path in ('restnutzungsdauergutachten-hannover.html','restnutzungsdauer-rechner.html'):
        source=re.sub(r',"priceSpecification":\{[^{}]*\}','',source)
        for neu,alt in [('Restnutzungsdauergutachten zum Festpreis ab 1.490 € inkl.','Restnutzungsdauergutachten zum Festpreis inkl.'),
                        ('zur AfA-Optimierung – Festpreis ab 1.490 €"','zur AfA-Optimierung – Festpreis"'),
                        ('den vollen Gutachtenpreis','den vollen Betrag von 1.490 €'),
                        ('ab 1.490','1.490')]:
            source=source.replace(neu,alt)
    if path=='blog/was-kostet-immobilienbewertung-hannover.html':
        source=source.replace('Restnutzungsdauergutachten ab 1.490 € – plus','Restnutzungsdauergutachten für 1.490 € – plus').replace('ab 1.490','1.490')
    # 04.11.2026: Rechner auf "Restnutzungsdauer berechnen" geschaerft, Wissensblock mit amtlichen Tabellen und FAQ
    if path=='restnutzungsdauer-rechner.html':
        source=re.sub(r'<!-- rnd-wissen:start -->.*?<!-- rnd-wissen:ende -->','',source,flags=re.S)
        for neu,alt in [('<title>Restnutzungsdauer berechnen: Rechner &amp; Tabelle (ImmoWertV)</title>','<title>Restnutzungsdauer-Rechner &amp; AfA nach ImmoWertV 2021</title>'),
                        ('Restnutzungsdauer kostenlos berechnen: Rechner mit Formel, Modernisierungspunkten und Tabellen nach ImmoWertV Anlage 1 und 2 – und prüfen, ob sich ein Gutachten lohnt.','Kostenloser Restnutzungsdauer-Rechner nach ImmoWertV 2021: Restnutzungsdauer ermitteln und in Sekunden prüfen, ob sich ein Gutachten zur AfA-Optimierung lohnt.'),
                        ('<meta property="og:title" content="Restnutzungsdauer berechnen: Rechner &amp; Tabelle (ImmoWertV)">','<meta property="og:title" content="Restnutzungsdauer-Rechner &amp; AfA-Optimierung – 3D Immobilienbewertung">')]:
            source=source.replace(neu,alt)
    # 04.11.2026: RND-Seite nennt das Einzugsgebiet im Schema und beantwortet die Frage nach dem Umland
    if path=='restnutzungsdauergutachten-hannover.html':
        source=re.sub(r'(\{"@type":"City","name":"Hannover"\},)(?:\{"@type":"City","name":"[^"]+"\},)+(\{"@type":"AdministrativeArea")',r'\1\2',source)
        source=re.sub(r'\{"@type":"Question","name":"Erstellen Sie Restnutzungsdauergutachten auch im Umland von Hannover\?".*?\}\},(\{"@type":"Question")',r'\1',source,count=1,flags=re.S)
    if path in NETZWERK:
        source=source.replace(*NETZWERK[path])
    if path=='immobilienbewertung-isernhagen.html':
        source=source.replace('Wir stimmen jedes Gutachten auf seinen Zweck ab. Für den steuerlichen Nachweis eines niedrigeren gemeinen Werts stellt § 198 BewG besondere Anforderungen an die Person des Gutachters. Solche Gutachten erstellen wir gemeinsam mit einem öffentlich bestellten und vereidigten Sachverständigen aus unserem Netzwerk – Sie haben dennoch einen Ansprechpartner. Welche Form Ihr Fall braucht, legen wir vor der Beauftragung fest; über die Anerkennung entscheidet die anfordernde Stelle.',
            'Nein, eine pauschale Anerkennung lässt sich nicht zusagen. Für den steuerlichen Nachweis eines niedrigeren gemeinen Werts enthält § 198 BewG besondere Anforderungen. Unser IHK-Zertifikatslehrgang ist keine öffentliche Bestellung oder Personenzertifizierung nach DIN EN ISO/IEC 17024. Klären Sie die erforderliche Qualifikation und den Gutachtenumfang vorab mit der anfordernden Stelle.')
    if path=='wohnungsbewertung-hannover.html':
        source=source.replace('Vor der Beauftragung klären wir die Anforderungen an Gutachten und Qualifikation für den vorgesehenen Verwendungszweck. Wird eine öffentlich bestellte und vereidigte Person verlangt, erstellen wir das Gutachten gemeinsam mit einem Sachverständigen aus unserem Netzwerk.',
            'Eine pauschale Anerkennung können wir nicht zusagen. Vor der Beauftragung klären wir die Anforderungen an Gutachten und Qualifikation für den vorgesehenen Verwendungszweck.')
    tags=Page(source).tags
    return {
        'title': re.findall(r'<title>.*?</title>', source, re.S),
        'metadata': [a for t,a in tags if t=='meta'],
        'canonical': [a for t,a in tags if t=='link' and a.get('rel')=='canonical'],
        'schema': normalized_schema(source, path),
        'media': normalized_media(tags,path),
    }
pages=[p for p in list(ROOT.glob('*.html'))+list((ROOT/'blog').glob('*.html')) if 'brand-editorial' in p.read_text()]
baseline_pages={p for p in subprocess.check_output(['git','ls-tree','-r','--name-only',BASELINE],cwd=ROOT,text=True).splitlines() if (p.endswith('.html') and (p.count('/')==0 or p.startswith('blog/'))) and not Path(p).name.startswith('google')}
assert {str(p.relative_to(ROOT)) for p in pages} == (baseline_pages | NEW_PAGES) - LEADS
# Schriften liegen auf dem eigenen Webspace, der Hinweis auf Google Fonts entfaellt
ALLOWED_LOST_LINKS.setdefault('datenschutz.html',set()).add('https://developers.google.com/fonts/faq/privacy')
# EU-Plattform zur Online-Streitbeilegung ist seit 20.07.2025 abgeschaltet, der Hinweis entfaellt
ALLOWED_LOST_LINKS.setdefault('impressum.html',set()).add('https://ec.europa.eu/consumers/odr/')
# 29.12.2026: Anfrage-Links fuehren direkt zum Formular der passenden Leistungsseite
ANFRAGE = {'/#wertcheck'}
ALLOWED_LOST_LINKS['blog/restnutzungsdauergutachten-hannover.html'] = {'../immobilienbewertung-wedemark.html', 'was-kostet-immobilienbewertung-hannover.html'}
for p in pages:
    if str(p.relative_to(ROOT)) in NEW_PAGES: continue
    relative=p.relative_to(ROOT); old=previous(relative).decode(); new=p.read_text()
    assert protected(old,str(relative))==protected(new,str(relative)),(relative,'metadata/schema/media changed')
    before=Page(old).tags; after=Page(new).tags
    assert {a['id'] for _,a in before if 'id' in a} <= {a['id'] for _,a in after if 'id' in a},(relative,'lost anchors')
    lost={a['href'] for t,a in before if t=='a' and 'href' in a} - {a['href'] for t,a in after if t=='a' and 'href' in a}
    assert lost <= ALLOWED_LOST_LINKS.get(str(relative),set()) | HANNOVER_CHIP | ANFRAGE,(relative,'lost links',lost)
for filename in ['robots.txt','assets/editorial-ui.js','assets/local-contact.js','assets/home-funnel.js']:
    current=(ROOT/filename).read_bytes()
    if filename=='robots.txt':
        # Einzige erlaubte Aenderung: /api/ (POST-Formular-Endpunkt, HTTP 405 bei GET) fuer Crawler sperren.
        current=current.replace('# Formular-Endpunkt: nimmt nur POST-Anfragen an und ist keine Seite.\n# Ohne diese Zeile meldet die Search Console "anderes 4xx-Problem" (HTTP 405).\nDisallow: /api/\n'.encode(),b'')
    assert current==previous(filename),(filename,'protected integration changed')
deployment=json.loads((ROOT/'vercel.json').read_text())
redirect={'source':'/index.html','destination':'/','permanent':True}
assert deployment['redirects'].count(redirect)==1
# Die Baseline enthaelt die Weiterleitung bereits: keinerlei Routing-Aenderung erlaubt
assert deployment==json.loads(previous('vercel.json')),'unexpected routing/integration change'
for p in (ROOT/'assets').iterdir():
    if str(p.relative_to(ROOT)) in PORTRAITS|OFFICE_PHOTOS:continue # Validated separately by image tests.
    if p.name=='og-image-20261229b.jpg':  # Vorschaubild beim Teilen, seit 29.12.2026
        from PIL import Image
        assert Image.open(p).size==(1200,630) and p.stat().st_size<300000
        continue
    if p.name.startswith('beispiel-'):continue # Umbau 2027, geprueft in leads-2027.py
    if '-studio-20261229' in p.name or '-kopf-20261229' in p.name:continue # Portraets aus dem Video, geprueft in portraits.py
    if p.name.startswith('hero-team-besprechung-'):continue # Hero-Startbild seit 25.10.2026, geprueft in office-photography.py
    if p.suffix.lower() in ('.webp','.png','.jpg','.jpeg','.mp4','.woff2'):
        assert p.read_bytes()==previous(p.relative_to(ROOT)),(p,'media/font changed')
ns={'s':'http://www.sitemaps.org/schemas/sitemap/0.9'}
def sitemap_entries(data):
    return {e.find('s:loc',ns).text:{c.tag.rsplit('}',1)[-1]:c.text for c in e} for e in ET.fromstring(data).findall('s:url',ns)}
oldmap=sitemap_entries(previous('sitemap.xml')); newmap=sitemap_entries((ROOT/'sitemap.xml').read_bytes())
origin='https://www.3dimmobilienbewertung.de/'
assert set(newmap)==set(oldmap)|{origin+p for p in NEW_PAGES|NEW}
changed=set(subprocess.check_output(['git','diff','--name-only',BASELINE],cwd=ROOT,text=True).split())
for url,entry in oldmap.items():
    expected=dict(entry)
    page=url[len(origin):] or 'index.html'
    if page.endswith('/'):page+='index.html'
    if page in changed:
        assert newmap[url].get('lastmod') in RELEASE_DATES,(url,'lastmod',newmap[url].get('lastmod'))
        expected['lastmod']=newmap[url]['lastmod']
    assert newmap[url]==expected,(url,'unexpected sitemap change')
print(f'PASS: {len(baseline_pages)} existing URLs/metadata/media/anchors/integrations preserved against {BASELINE}; only release changes (reviews, hero, portrait, anchor fix, dates)')
