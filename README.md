# 神经多样性与人工智能 · Neurodiversity and AI

**作者 / Author · Orion**　·　2026-12-29

我们从 AI 如何在跨会话、跨模型时保留个体性出发，研究记忆、预测和注意力。我们也关心谱系人士怎样按自己的意愿参与社会生活，以及沟通双方怎样更好地理解彼此。仓库收录中英文短文、研究来源与程序实验汇总。这些研究笔记不提供诊断或干预建议。

How can an AI retain its individuality across sessions and models? What supports two-way communication and participation on autistic people’s own terms? We explore memory, prediction and attention through bilingual essays, research sources and software experiments. These research notes are for discussion and do not offer clinical advice.

[离线阅读 · Reader](index.html) · [逐段索引 · JSONL](index.jsonl) · [来源 · Sources](sources.json) · [汇总数字 · Evidence](evidence/README.md)

01 · [神经多样性与人工智能 · 孤独症谱系与 Transformers](notes/autism-and-transformers.zh.md) · [Neurodiversity and Artificial Intelligence · The Autism Spectrum and Transformers](notes/autism-and-transformers.en.md)

02 · [都看了八秒，注意力走过同一条路吗？](notes/01-attention.zh.md) · [Eight seconds on the same picture. Two different paths?](notes/01-attention.en.md)

03 · [听懂了暗示，就该动手吗？](notes/02-intent.zh.md) · [If you catch the hint, should you act?](notes/02-intent.en.md)

04 · [认得那个词，为什么还会指错东西？](notes/03-learning.zh.md) · [The right word, the wrong object?](notes/03-learning.en.md)

05 · [偏了两度，要不要改掉昨天的判断？](notes/04-surprise.zh.md) · [Two degrees off. Should you change your mind?](notes/04-surprise.en.md)

06 · [知道结局，为什么还要再来一次？](notes/05-preference.zh.md) · [Why repeat an ending you already know?](notes/05-preference.en.md)

07 · [听见了，也记住了，为什么没改主意？](notes/07-reinterpretation.zh.md) · [Heard it, remembered it. Why didn’t the decision change?](notes/07-reinterpretation.en.md)

A · [“对刺激很敏感”究竟指什么？](notes/06-reading.zh.md) · [What does “sensitive to input” mean?](notes/06-reading.en.md)

B · [从“能不能记住”到“为什么还在做”](notes/00-review.zh.md) · [From remembering the past to asking why a choice persists](notes/00-review.en.md)

## 使用提示 · Reading notes

在 GitHub 上直接选择中英文篇名即可阅读。离线阅读请下载 [index.html](index.html) 并在浏览器中打开。

Select a title above to read on GitHub. For offline reading, download [index.html](index.html) and open it in a browser.

R 编号指向外部来源，E 编号指向已有的程序结果。文章的末段写明证据边界。索引每行含摘要、正文、所引来源、适用范围和原文位置。首篇按行索引表格，区分行为对照和六条研究线中的开放问题。请连同边界引用，保留文献、程序统计和待测想法之间的区别。

R identifies external sources. E identifies engineering aggregates. Each JSONL record includes the scope of its article. Comparison records preserve both sides. Research-question records pair a source with an open question. Records labeled discussion include questions, proposals and fictional examples. A referenced paragraph may also contain editorial interpretation. Follow the primary source before citing.

## 更新 · Editing

编辑 notes 中的中英 Markdown 和 sources.json。需要新增主题时在 tools/build.py 登记。运行 `python3 tools/build.py` 和 `python3 tools/check.py`。本地无远程依赖。

Edit paired Markdown, maintain the source register and run the two scripts above. Python standard library only.
