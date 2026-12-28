# 六组数字如何读 · How to read the numbers

**作者 / Author · Orion**　·　[汇总数据 · Counts](counts.json) · [返回目录 · Contents](../README.md)

以下为已有工程实验的汇总复核。本稿提供汇总计数和评分口径，足够复算下列数字，无法独立重跑原训练。外部数据作者不对这里的二次分析负责。没有儿童测评或临床数据。

These are aggregate checks of earlier engineering work. Counts support arithmetic checks only. They cannot reproduce training. Reanalyses are our own. No participant-level or clinical records are included.

| 编号 / ID | 问了什么 / Question | 观察 / Result | 不能推断 / Limit |
| --- | --- | --- | --- |
| [E1](#e1) | 历史何时拖后腿？ · Goal switches | 总体多备齐 23,719 次，目标切换时净少 500 次 · +23,719 overall, −500 at switches | 证据充分不代表答对 · Sufficiency ≠ accuracy |
| [E2](#e2) | 选得不同就有偏好吗？ · Choice | 双优条件下 29.37% 选得不同，全部题中 12.71% 两边都最佳且不同 · 29.37% diverged, 12.71% both optimal and different | 不能据此判断主观体验 · No claim about feelings |
| [E3](#e3) | 给误差加权总有用吗？ · Signal weighting | 平均命中 16.25 → 10.38，满分 37 · Fewer hits after scaling | 机器数据不能验证人脑假说 · Machine series only |
| [E4](#e4) | 总分能否掩盖遗漏？ · Rare labels | 98.76% 准确率，340 条目标台词全部错过 · All 340 targets missed | 影视台词不能代表日常交流 · Scripted lines only |
| [E5](#e5) | 找到同类就认出了原件？ · Reference | 300 次把新物当旧物，265 次指向同系列 · 265 of 300 pointed within family | 统计程序的选择 · Program errors only |
| [E6](#e6) | 总空闲时间相同就够了吗？ · Timing | 同为 118 分钟，整理 0 次或 60 次 · 0 vs 60 passes in equal idle time | 没有测量生理睡眠 · Scheduling only |

## E1

目标切换 · Goal switching · 合成配对回放 / simulation

12 组线索映射，7 种非空目标组合，每步三处查两处。核齐所有必需项或发现一个必需项失败，就算证据充分。每步清空历史、沿用历史与反馈、遇到线索首选与旧先验首选冲突就重置，分别对应 cut、feedback、conflict。全部 209,952 步包含 8,748 个起点。清空与保留时分别备齐 173,349 和 197,068 次。只看 20,792 个切换步，清空时 17,030 次，保留时 16,530 次。再与保留比较，冲突重置在切换时净挽回 198 次，延续时净损失 2,117 次。

With two checks among three locations, evidence suffices if all required locations are checked or a required failure is found. Twelve mappings and seven nonempty goals. The branches reset each step, carry feedback, or reset on apparent conflict. Counts include starts. Switch losses measure evidence availability, not final answer quality.

## E2

选择分歧 · Choice disagreement · 合成学习 / simulation

32 对匹配环境，每对评估 256 道留出题，192 KiB 状态。两程序第一步不同且成功，之后各学各的反馈。100 万步时单优与双优首选分歧为 3.21% 和 29.37%。双优下双方都最佳且不同占全部题 12.71%。以上比例均以各自条件下的全部测试题为分母，以百分比表示。

32 matched environments, 256 held-out cases each, 192 KiB state. Agents started with different successful choices and learned from their own feedback. Percentages use all held-out cases per condition after one million steps. Errors contribute to disagreement.

## E3

异常检测 · Signal detection · [NAB](https://github.com/numenta/NAB/blob/ea702d75cc2258d9d7dd35ca8e5e2539d71f3140/data/README.md)

21 条机器时间序列，37 个测试标注点。各方法每次选 186 个候选，容许偏差为前后 6 个采样点。原始潜空间误差与按近期误差缩放的八次命中数逐次保留。均值 16.25 和 10.375。自定离线评分。

21 machine series, 37 test labels, 186 candidates per method per run. Within six samples either side. Eight initializations. Mean hits of 16.25 raw and 10.375 scaled. Custom offline metric outside the official NAB scoring scheme.

## E4

少数类 · Rare labels · [CPED](https://arxiv.org/abs/2205.14727)

9 部测试剧共 27,438 句，标签为命令 192、反讽 148、其余 27,098。恒猜其余的准确率约 98.76%。附加的反讽平均精确率 AP 衡量排序。用当前及前一句的 GRU，AP 约 0.0252。按前段角色真标签校正约 0.0399，换成全剧校正约 0.0415，用自身猜测则约 0.0173。未测日常交流。

Nine test shows. Always predicting the residual class misses all 340 target lines. Irony AP ranks a two-turn GRU and updates using prior scene labels by actor or show, or self-predictions. AP is not accuracy. Script tags cannot establish real intent.

## E5

指认 · Reference · [Ji et al.](https://arxiv.org/abs/2509.05566) · [Data](https://doi.org/10.5061/dryad.fn2z34v8c)

151 对搭档，3,020 次指认，302 次原件，2,718 次新物。程序可以不作链接。458 个链接为指对原件 155、旧物间错认 3、新物指回同系列 265、新物指向其他系列 35。同系列标签只用于事后评分。

151 dyads, 3,020 trials, 302 old and 2,718 new objects. The program could abstain. Of 458 links, 155 retrieved originals, three confused originals, 265 mapped new shapes to the same family and 35 to other families. Family labels were for scoring only.

## E6

空档 · Idle intervals · 虚拟时钟 / virtual clock

120 轮共 7,080 秒空档，每轮增加 4 条，启动门槛是连续空闲 60 秒。每段 59 秒时完成 0 次，剩 480 条。交替 20 秒与 98 秒时完成 60 次，剩 0 条。测量的是调度程序。

120 rounds with four additions each, 7,080 idle seconds and a 60-second continuous threshold. Fixed 59-second gaps left 480 entries. Alternating 20 and 98 seconds completed 60 passes and cleared the queue. This measures a scheduler.
