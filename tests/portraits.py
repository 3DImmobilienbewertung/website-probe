"""Only approved portraits change; natural dimensions and person labels agree."""
from pathlib import Path
from html.parser import HTMLParser
from PIL import Image
import subprocess
from leads_pages import LEADS
ROOT=Path(__file__).resolve().parents[1]
class Page(HTMLParser):
    def __init__(self,s):super().__init__();self.images=[];self.feed(s)
    def handle_starttag(self,t,a):
        if t=='img':self.images.append(dict(a))
count=0;pages=0
for p in ROOT.glob('*.html'):
    if p.name in LEADS: continue
    source=p.read_text();portraits=[a for a in Page(source).images if any(v in a.get('src','') for v in ('donnarumma-20260928','donnarumma-20261022'))]
    if not portraits:continue
    pages+=1
    assert '/assets/portraits-20260928.css' in source
    assert '/assets/team-1.webp' not in source and '/assets/team-2.webp' not in source
    for a in portraits:
        image=Image.open(ROOT/a['src'].lstrip('/'))
        assert image.size==(int(a['width']),int(a['height']))
        assert image.format=='WEBP' and 'exif' not in image.info
        name='Nandino' if 'nandino-' in a['src'] else 'Vito'
        assert name+' Donnarumma' in a['alt']
        assert a['class']=='office-portrait'
        small='-small.webp' in a['src']
        # Nandinos Studioportraet vom 22.10.2026 (vom Inhaber freigegeben) hat 960x1200
        large=(960,1200) if 'nandino-donnarumma-20261022' in a['src'] else (800,1000)
        assert image.size==((160,200) if small else large)
        assert (ROOT/a['src'].lstrip('/')).stat().st_size<(10000 if small else 80000)
        if 'srcset' in a:
            for part in a['srcset'].split(','):
                fn,d=part.strip().split();pic=Image.open(ROOT/fn.lstrip('/'))
                assert pic.format=='WEBP' and pic.width==int(a['width'])*int(d[:-1].rstrip('x') or 1)
        count+=1
assert (pages,count)==(0,0),(pages,count)  # seit 29.12.2026 alle im Aufbau 2027
for name in sorted(LEADS):
    for a in Page((ROOT/name).read_text()).images:
        if '-studio-20261229' not in a.get('src',''):continue
        person='Nandino' if 'nandino-' in a['src'] else 'Vito'
        assert a['alt'].startswith(person+' Donnarumma'),name
        for part in a['srcset'].split(','):
            fn,d=part.strip().split();f=ROOT/fn.lstrip('/');assert f.stat().st_size<80000
            with Image.open(f) as pic:assert pic.format=='WEBP' and pic.width==int(d[:-1]) and 'exif' not in pic.info
        count+=1
assert count>=60,count
for n in ('nandino','vito'):
    f=ROOT/f'assets/{n}-donnarumma-kopf-20261229f.webp'
    with Image.open(f) as pic:assert pic.format=='WEBP' and pic.size==(200,200) and 'exif' not in pic.info
for f in ROOT.glob('*.html'):assert 'donnarumma-20261022' not in f.read_text() and 'donnarumma-20260928' not in f.read_text(),(f,'altes Portraet')
for name in ('team-1.webp','team-2.webp','team-1.jpg','team-2.jpg'):
    assert (ROOT/'assets'/name).read_bytes()==subprocess.check_output(['git','show','95d254a:assets/'+name],cwd=ROOT)
print(f'PASS: {count} correctly labelled portraits on rebuilt pages, dimensions and WebP budgets, original assets retained')
