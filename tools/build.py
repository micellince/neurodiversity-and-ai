"""Generate an offline bilingual reader, navigation and paragraph-level records. Python 3.9+."""
from pathlib import Path
import json, re, html
D=Path(__file__).resolve().parents[1]
AUTHOR='Orion'
S=json.loads((D/'sources.json').read_text())
E=json.loads((D/'evidence/counts.json').read_text())
# Reader order is independent of legacy file names and stable section anchors.
topics={
'opening':('孤独症谱系与 Transformers','Autism and Transformers','神经多样性 / neurodiversity, 孤独症谱系 / autism spectrum, ASD, 谱系儿童 / autistic children, 优势与困难 / strengths and difficulties, Transformer, JEPA, Attention, 丘脑 / thalamus, visual search, statistical learning, generalization, pragmatics, rule switching, goal selection, GRU, 预测误差 / prediction error, 个体性 / individuality, 自主性 / autonomy, 双向沟通 / two-way communication, 社会参与 / social participation'),
'00':('七日回顾','Retrospective','目标切换 / goal switching, goal shielding, memory, agency'),
'01':('看与回看','Attention','孤独症 / autism, ADHD, monotropism, disengagement, springy attention, multi-turn LLM'),
'02':('听懂暗示','Pragmatics','间接请求 / indirect request, pragmatics, irony, LLM evaluation'),
'03':('学会一个词','Learning','统计学习 / statistical learning, word segmentation, tokenizer, generalization'),
'04':('预测与意外','Prediction','精度加权 / precision weighting, predictive processing, I-JEPA'),
'05':('形成偏好','Preference','内稳态 / homeostasis, incentive salience, reward prediction error, autonomy'),
'07':('线索与判断','Changing a judgment','autism, 孤独症, 反讽 / irony, 意图 / intent, 旁听 / overhearing, monotropism, 因果注意力 / causal attention, multi-head attention, cue integration'),
'06':('六条研究线','Reading map','神经调制 / neuromodulation, excitation and inhibition, triple network, intense world theory')}
order=['opening','01','02','03','04','05','07','06','00']
number=dict(zip(order,('01','02','03','04','05','06','07','A','B')))
assert set(order)==set(topics)==set(number)
esc=html.escape
# An article link names its sibling file in Markdown and its section in the single-page reader.
note_links={p.name:'#'+p.stem.split('.')[-1]+'-'+('opening' if p.name.startswith('autism-and-transformers.') else p.name[:2])
            for p in (D/'notes').glob('*.md')}
def blocks(path):
    return [p.strip() for p in (D/path).read_text().strip().split('\n\n') if p.strip()]
def md(s):
    s=esc(s)
    s=re.sub(r'\*\*(.+?)\*\*',r'<strong>\1</strong>',s)
    def link(m):
        k,u=m.groups()
        if k in S:
            assert u==S[k]['url']
            return f'<a class="ref" href="{u}" title="{esc(S[k]["title"])}">{k}</a>'
        if k in E:
            return f'<a class="ref data" href="#{k}">{k}</a>'
        return f'<a href="{note_links.get(u,u)}">{k}</a>'
    return re.sub(r'\[([^]]+)\]\(([^)]+)\)',link,s)
def clean(t):
    t=re.sub(r'\[([^]]+)\]\([^)]+\.md\)',r'\1',t)
    return re.sub(r'\[[RE]\d+\]\([^)]+\)','',t).replace('**','').strip()
pages=[]
records=[]
used=set()
readme=['# 神经多样性与人工智能 · Neurodiversity and AI',f'**作者 / Author · {AUTHOR}**　·　2026-12-29','我们从 AI 如何在跨会话、跨模型时保留个体性出发，研究记忆、预测和注意力。我们也关心谱系人士怎样按自己的意愿参与社会生活，以及沟通双方怎样更好地理解彼此。仓库收录中英文短文、研究来源与程序实验汇总。这些研究笔记不提供诊断或干预建议。','How can an AI retain its individuality across sessions and models? What supports two-way communication and participation on autistic people’s own terms? We explore memory, prediction and attention through bilingual essays, research sources and software experiments. These research notes are for discussion and do not offer clinical advice.','[离线阅读 · Reader](index.html) · [逐段索引 · JSONL](index.jsonl) · [来源 · Sources](sources.json) · [汇总数字 · Evidence](evidence/README.md)']
for i in order:
    z,e,tags=topics[i]
    entry=[]
    for lang in ('zh','en'):
        pattern='autism-and-transformers' if i=='opening' else i+'-*'
        p,=sorted((D/'notes').glob(f'{pattern}.{lang}.md'))
        link=p.relative_to(D).as_posix()
        pp=blocks(link)
        subtitle=pp.pop(1)[3:] if i=='opening' else ''
        byline=pp.pop(1)
        assert byline==(f'**作者 · {AUTHOR}**' if lang=='zh' else f'**By {AUTHOR}**')
        title,summary=pp[0][2:],pp[1][2:]
        assert pp[0].startswith('# ') and pp[1].startswith('> ') and pp[-1].startswith('**')
        limit=clean(pp[-1]).split('　',1)[1]
        label=title+(' · '+subtitle if subtitle else '')
        entry.append(f'[{label}]({link})')
        page=f'{lang}-{i}'
        content=[]
        heading=title
        def add_record(aid,part,kind=None):
            ids=re.findall(r'\[([RE]\d+)\]',part)
            assert all(k in S or k in E for k in ids)
            used.update(ids)
            if not kind:
                kind='analysis' if any(k in E for k in ids) else ('literature' if ids else 'discussion')
            records.append(dict(id=aid,author=AUTHOR,language=lang,document=p.stem.split('.')[0],title=title,subtitle=subtitle,order=number[i],topics=tags,abstract=summary,section=heading,text=clean(part),type=kind,scope=limit,source_ids=ids,external_sources=[S[k] for k in ids if k in S],evidence=['evidence/README.md#'+k.lower() for k in ids if k in E],markdown=link,reader='index.html#'+aid,revision_date="2026-12-29" if i=="07" else "2026-12-28",status='published'))
            return kind
        for j,part in enumerate(pp[2:],1):
            aid=f'{page}-{j:02}'
            if part.startswith('## '):
                heading=part[3:]
                content.append(f'<h3 id="{aid}">{md(heading)}</h3>')
                continue
            if part.startswith('| '):
                # Each comparison must survive retrieval with both groups and sources intact.
                head,divider,*rows=[[v.strip() for v in line.strip('|').split('|')] for line in part.splitlines()]
                assert len(head)==3 and divider==['---']*3 and rows
                kind='research-question' if head[0] in ('研究方向','Research area') else 'comparison'
                if i=='07':
                    kind='literature-comparison'
                content.append(f'<table class="comparison" id="{aid}" aria-label="{esc(heading)}"><thead><tr>')
                content.extend(f'<th scope="col">{md(v)}</th>' for v in head)
                content.append('</tr></thead><tbody>')
                for n,(subject,left,right) in enumerate(rows,1):
                    rid=f'{aid}-{n}'
                    add_record(rid,f'{subject} · {head[1]} — {left} · {head[2]} — {right}',kind)
                    content.append(f'<tr id="{rid}"><th scope="row">{md(subject)}</th>')
                    for name,value in zip(head[1:],(left,right)):
                        content.append(f'<td data-side="{esc(name)}">{md(value)}</td>')
                    content.append('</tr>')
                content.append('</tbody></table>')
                continue
            if i=='01' and j==6:
                labels=('桥','伞','示意 · 一格一秒','甲','乙') if lang=='zh' else ('Bridge','Umbrella','Illustration · one second per cell','A','B')
                rows=''
                for name,trace in zip(labels[3:],['0000000011','0110000000']):
                    rows+=f'<div class="row"><b>{name}</b>'+''.join(f'<i class="v{x}">{k+1}</i>' for k,x in enumerate(trace))+'</div>'
                content.append(f'<figure aria-hidden="true"><div class="legend">{labels[2]} <b>{labels[0]}</b> <b>{labels[1]}</b></div>{rows}</figure>')
            kind=add_record(aid,part,'limit' if j==len(pp)-2 else None)
            content.append(f'<p class="{kind}" id="{aid}">{md(part)}</p>')
        pages.append((lang,i,page,title,subtitle,summary,''.join(content)))
    readme.append(f'{number[i]} · '+ ' · '.join(entry))
assert used==set(S)|set(E)
readme.extend(['## 使用提示 · Reading notes',
'在 GitHub 上直接选择中英文篇名即可阅读。离线阅读请下载 [index.html](index.html) 并在浏览器中打开。',
'Select a title above to read on GitHub. For offline reading, download [index.html](index.html) and open it in a browser.','R 编号指向外部来源，E 编号指向已有的程序结果。文章的末段写明证据边界。索引每行含摘要、正文、所引来源、适用范围和原文位置。首篇按行索引表格，区分行为对照和六条研究线中的开放问题。请连同边界引用，保留文献、程序统计和待测想法之间的区别。','R identifies external sources. E identifies engineering aggregates. Each JSONL record includes the scope of its article. Comparison records preserve both sides. Research-question records pair a source with an open question. Records labeled discussion include questions, proposals and fictional examples. A referenced paragraph may also contain editorial interpretation. Follow the primary source before citing.','## 更新 · Editing','编辑 notes 中的中英 Markdown 和 sources.json。需要新增主题时在 tools/build.py 登记。运行 `python3 tools/build.py` 和 `python3 tools/check.py`。本地无远程依赖。','Edit paired Markdown, maintain the source register and run the two scripts above. Python standard library only.'])
(D/'README.md').write_text('\n\n'.join(readme)+'\n')
(D/'index.jsonl').write_text(''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in records))
out=['''<!doctype html><html lang="zh-Hans"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>神经多样性与人工智能 · 孤独症谱系与 Transformers | The Autism Spectrum and Transformers</title><meta name="description" content="孤独症谱系与 Transformers。从 AI 的自主性与个体性，谈到预测、注意、双向沟通与自主参与。Neurodiversity and Artificial Intelligence. The Autism Spectrum and Transformers."><meta name="author" content="Orion"><style>''',(D/'tools/style.css').read_text(),'''</style></head><body>
<header><a href="#top" class="brand"><span>◒</span> NEURODIVERSITY &amp; AI</a><span class="status">Orion　/　Research notes</span><div><a class="language" data-lang="zh" href="#zh">中文</a> <a class="language" data-lang="en" href="#en">EN</a></div></header><main id="top">''']
for lang in ['zh','en']:
    zh=lang=='zh'
    lead=next(a for a in pages if a[0]==lang and a[1]=='opening')
    h,blurb=map(esc,lead[3:5])
    nav=''.join(f'<a href="#{lang}-{i}"><small>{number[i]}</small> {topics[i][int(not zh)]}</a>' for i in order)
    legend='R 指向外部文献，E 指向程序实验。文中的示例与研究结果分开标注。' if zh else 'R links to sources, E to software results. Examples are distinct from research findings.'
    out.append(f'<section id="{lang}" lang="{("zh-Hans" if zh else "en")}"><div class="intro" id="{lang}-opening"><small>№ 01　 /　{AUTHOR}　 /　22 — 29 DEC 2026</small><h1 id="{lang}-title">{h}</h1><h2 id="{lang}-subtitle">{blurb}</h2></div><aside><nav>{nav}<a href="#evidence">∑　{"六组实验" if zh else "Experiments"}</a><a href="#refs">↗　{"查文献" if zh else "Sources"}</a></nav><div class="hint">{legend}</div></aside><div class="notes">')
    for l,i,page,title,subtitle,summary,content in pages:
        if l!=lang:continue
        if i=='opening':
            head=f'<article id="{page}-text" aria-labelledby="{l}-title {l}-subtitle">'
        else:
            head=f'<article id="{page}"><small>{number[i]}　 /　{topics[i][int(not zh)]}　 /　{AUTHOR}</small><h2>{esc(title)}</h2>'
        out.append(head+f'<p class="abstract">{esc(summary)}</p>{content}<a class="up" href="#{lang}">↑　{"目录" if zh else "Contents"}</a></article>')
    out.append('</div></section>')
out.append('<footer id="evidence"><h2>六组实验 · Evidence</h2>')
for p in blocks('evidence/README.md')[2:]:
    if p.startswith('| '):
        table=[[cell.strip() for cell in row.strip('|').split('|')] for row in p.splitlines()]
        out.append('<div class="experiments">')
        for cell,question,result,limit in table[2:]:
            key,=re.findall(r"^\[(E\d+)\]\(#e\d+\)$",cell)
            assert key in E
            out.append(f'<div><a href="#{key}">{key}　{esc(question)}</a><p>{esc(result)}</p><span>{esc(limit)}</span></div>')
        out.append('</div>')
    elif p.startswith('## '):
        out.append(f'<h3 id="{p[3:]}">{p[3:]}</h3>')
    else:out.append(f'<p>{md(p)}</p>')
out.append('<h2 id="refs">来源 · Sources</h2>')
for k,r in S.items():
    out.append(f'<p class="source"><small>{k}　{esc(r["kind"])}</small><br><a href="{r["url"]}">{esc(r["title"])}</a></p>')
out.append('''<a href="#top">↑　目录 · Contents</a></footer></main><script>
const q=s=>document.querySelector(s);
let current='zh';
function show(){
 const h=location.hash.slice(1),l=h.match(/^(zh|en)($|-)/);
 if(l)current=l[1];
 for(let lang of ['zh','en']){q('#'+lang).hidden=lang!==current;q('[data-lang="'+lang+'"]').setAttribute('aria-current',String(lang===current))}
 document.documentElement.lang=current==='zh'?'zh-Hans':'en';
 if(h)document.getElementById(h)?.scrollIntoView();else window.scrollTo(0,0)
}
for(const a of document.querySelectorAll('.language'))a.onclick=()=>{
 let n=Array.from(q('#'+current).querySelectorAll('article')).reverse().find(t=>t.getBoundingClientRect().top<=145);
 a.href='#'+a.dataset.lang+(n&&q('footer').getBoundingClientRect().top>120?n.id.slice(2).replace('-text',''):'');
};
addEventListener('hashchange',show);show()
</script></body></html>''')
(D/'index.html').write_text('\n'.join(out))
print(len(pages),'texts',len(records),'records')
