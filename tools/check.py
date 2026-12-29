"""Local lint and arithmetic checks only. Does not retrain any model or fetch URLs."""
from pathlib import Path
from html.parser import HTMLParser
import re,json,statistics
D=Path(__file__).resolve().parents[1]
read=lambda name:(D/name).read_text()
d=json.loads(read('evidence/counts.json'))
s=json.loads(read('sources.json'))
for key,row in d['E1'].items():
    if key in ('all','switch'):
        print(key, [round(100*row[k]/row['n'],2) for k in ('cut','feedback')])
for k in ('cut','feedback','conflict','n'):
    assert d['E1']['all'][k]==sum(d['E1'][g][k] for g in ('start','switch','same'))
assert d['E1']['switch']['conflict']-d['E1']['switch']['feedback']==198
assert d['E1']['same']['feedback']-d['E1']['same']['conflict']==2117
for row in d['E2'].values():
    assert abs(sum(row.values())-2*row['disagreement'])<.00001
assert [statistics.mean(d['E3'][t]) for t in ('raw','scale')]==[16.25,10.375]
a=d['E4']
assert round(100*(a['n']-a['command']-a['irony'])/a['n'],2)==98.76
a=d['E5']
assert a['n']==a['old']+a['new'] and a['offered']==a['hit']+a['wrongOld']+a['newToFamily']+a['newToOther']==458
assert d['E6']['paired']['gapSeconds']==d['E6']['fragmented']['gapSeconds']==120*59
class Doc(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids=set()
        self.links=set()
    def handle_starttag(self,t,attrs):
        a=dict(attrs)
        if 'id' in a:
            assert a['id'] not in self.ids
            self.ids.add(a['id'])
        if t=='a':self.links.add(a['href'])
assert all('Orion**' in p.read_text() for p in (D/'notes').glob('*.md'))
assert 'Orion**' in read('README.md') and 'Orion**' in read('evidence/README.md')
assert '<meta name="author" content="Orion">' in read('index.html')
doc=Doc()
doc.feed(read('index.html'))
assert all(u.startswith('https://') or u[1:] in doc.ids for u in doc.links)
for p in D.rglob('*.md'):
    for u in re.findall(r'\]\(([^)]+)\)',p.read_text()):
        if not u.startswith('https://'):
            name,_,fragment=u.partition('#')
            target=(p.parent/name) if name else p
            assert target.is_file(),(p,u)
            if fragment:
                headings={h.lower() for h in re.findall(r'^## (.+)$',target.read_text(),re.M)}
                assert fragment in headings,(p,u)
rs=[json.loads(r) for r in read('index.jsonl').splitlines()]
assert len(set(r['id'] for r in rs))==len(rs)
assert {v for r in rs for v in r['source_ids']}==set(d)|set(s)
for r in rs:
    assert r['scope'] and r['id'] in doc.ids and r['text'] and r['status']=='published' and r['author']=='Orion'
    if r['language']=='zh':
        en=next(t for t in rs if t['id']=='en'+r['id'][2:])
        assert en['source_ids']==r['source_ids']
for path in D.rglob('*'):
    if path.is_file() and '.git' not in path.parts and path.suffix in ('.md','.json','.jsonl','.html','.css'):
        assert not re.search(r'(?i)/Users/|file://|localhost|@gmail|[a-z]:\\\\Users|sk-[a-z0-9]{25}',path.read_text()),path
print(len(rs),'anchored paragraphs,',len(s),'source entries,',len(d),'aggregate groups')
assert d['E1']['all']['feedback'] - d['E1']['all']['cut'] == 23719
assert d['E1']['switch']['feedback'] - d['E1']['switch']['cut'] == -500
assert round(d['E2']['equal']['best_both_different'],2)==12.71
assert d['E4']['command']+d['E4']['irony']==340
for lang,title,subtitle in [('zh','神经多样性与人工智能','孤独症谱系与 Transformers'),('en','Neurodiversity and Artificial Intelligence','The Autism Spectrum and Transformers')]:
    items=[r for r in rs if r['language']==lang]
    assert list(dict.fromkeys(r['order'] for r in items))==['01','02','03','04','05','06','07','A','B']
    comparisons=[r for r in items if r['type']=='comparison']
    assert len(comparisons)==8
    rows=[r for r in items if r['type']=='literature-comparison']
    assert len(rows)==5 and all(r['order']=='07' and r['source_ids']==['R54'] for r in rows)
    accuracy=[(96.7,90.0),(83.6,73.2),(82.3,76.2),(84.1,76.0),(68.9,74.6)]
    assert [tuple(map(float,re.findall(r'(\d+\.\d+)%',r['text']))) for r in rows]==accuracy
    assert round(accuracy[-1][1]-accuracy[-1][0],1)==5.7
    assert all(r['scope'] and r['revision_date']=='2026-12-29' for r in rows)
    assert len([r for r in rs if r['language']=='zh'])==len([r for r in rs if r['language']=='en'])
    research=[r for r in items if r['type']=='research-question']
    assert len(research)==6 and all(r['order']=='01' and r['external_sources'] for r in research)
    opening=read('index.html').split(f'<article id="{lang}-opening-text"',1)[1].split('</article>',1)[0]
    assert [t.count('<th scope="row">') for t in re.findall(r'<table.*?</table>',opening,re.S)]==[4,4,6]
    assert all(f'href="#{lang}-{part}"' in opening for part in ('06','00'))
    assert all(f'href="#{experiment}"' in opening for experiment in ('E1','E2','E4'))
    assert all(r['order']=='01' and len(r['external_sources'])>=2 for r in comparisons)
    assert all(r['text'].count(' — ')==2 for r in comparisons)
    assert items[0]['title']==title and items[0]['subtitle']==subtitle
    assert all(r['document']=='autism-and-transformers' for r in items if r['order']=='01')
    assert all(w in ' '.join(r['text'] for r in items if r['order']=='01') for w in ['GRU','JEPA','Transformer','Silin',('丘脑' if lang=='zh' else 'thalamus')])
assert all('#'+k in doc.links and k in doc.ids for k in d)
