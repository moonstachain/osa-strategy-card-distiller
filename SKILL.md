---
name: osa-strategy-card-distiller
title: OSA 战略卡萃取器 — 逐字稿 → 一张高战略品质的 OSA 卡
version: 0.1.0
trigger: /osa-card
aliases: [osa-card, osa-distiller, osa-strategy-card, 萃取osa卡, osa卡, 高质量osa卡]
repo: https://github.com/moonstachain/osa-strategy-card-distiller
license: MIT
---

# OSA 战略卡萃取器 (osa-strategy-card-distiller)

把大量**会议逐字稿 / 聊天主字稿 / 走动式办公口语记录**，萃取成**少而密、经得起追问**的 OSA 战略卡。

> OSA = **O**bjective（要达成什么）× **S**trategy（靠什么赢）× **A**ction（当前在做什么），
> 沿 **能力域(横轴) × 三责任层(战略/管控/执行，纵轴)** 的矩阵铺开，一格一卡。

## 何时用

- 有一堆口语化的逐字稿，想沉淀成「CEO 能一眼看懂、能复核、能交接」的战略卡。
- 已经用 LLM 抽了一批卡，但**又多又水**（一篇会议抽 2-6 张、几百张糊脸），想知道怎么收敛成高质量。
- 想给「一张卡到底算不算高质量」建一把**可量化的尺**。

不要用于：单纯做逐字稿转写（那是上游）；做单文件战略 H5 地图（用 narrative-strategy-map）；纯仪表盘视觉（用 dashboard designer）。

## 核心洞察（这是本 skill 的 L4，先读）

> **一张高质量 OSA 卡，不是从「一篇逐字稿」里"抽"出来的，而是从「多篇逐字稿」里"收敛"出来、再被"拔高"、最后被"校准"出来的。**
>
> 逐字稿 → 卡的**抽取，只占质量的 ~20%**（它只完成 L1碎片 → L2特征）。
> 真正的高质量发生在抽取之后的三步，而绝大多数管道恰恰跳过它们：
>
> **高质量 = 收敛(fan-in) × 拔高(L3→L4 洞察) × 校准(trust)**

跳过这三步的典型症状 = **倒沙漏**：战略层卡数 > 执行层卡数（决策层比干活层还多），几百张 AI 自说自话的生料卡。这是 fan-out 假节点，不是 fan-in 真聚类。

## 七道质量门（验收一张卡是否"高质量"）

| # | 质量门 | 不合格 | 合格 |
|---|---|---|---|
| 1 | **单格单论断** | O 塞 3 件事 | O 收敛到**一句**最高杠杆最优解 |
| 2 | **O 过备选淘汰** | 只说要做什么 | 点名 ≥2 个被淘汰选项 + 为什么这个杠杆最高 |
| 3 | **S 爬到 L4/L5** | 停在 L2 分类 / L3 万能正确话 | 到 **L4 洞察**(捅灭其他观点那一个) + **L5 单**(可复现方法) |
| 4 | **数字来自原文** | 口语夸大照搬（"轻松五个亿"） | 每个数字逐字回 truth_source 核对，不推算 |
| 5 | **多源跨会议** | 1 条单薄引文撑大战略 | ≥2-3 条逐字引文，最好来自**多篇**会议互证 |
| 6 | **双轴定位准** | 啥都 v=5 | v=5 只留生死级；锁定 **高v×低m = 十倍格** |
| 7 | **trust 已校准** | claude-auto 自说自话 | v=5 卡过人工 `human-confirmed` 校准 |

> 第 3 关是分水岭。借 [info-5l](https://github.com/moonstachain/os-yuanli-info-5l) 的铁律：**不到 L4 不许收尾**。
> L4 洞察 = "观点的观点 —— 捅灭其他观点的那一个"。写不出它要捅灭的具体反论，就把 v 降到 ≤3。

详见 [references/quality-gates.md](references/quality-gates.md)（每门的 pass/fail 范例 + 自检问句）。

## 六段萃取管道（一张高质量卡的诞生链路）

```
L0 原料 → L1 逐字稿 → L2 抽碎片 → L3 跨会议聚类 → L4 合并成密卡 → L5 人工校准
 录音      verbatim    候选节点      同主题召回        一格一卡         human-confirmed
                       (~20% 质量)   ← 80% 的质量在这三段 →
```

- **L2 抽碎片**：每篇抽 2–6 个候选节点，逐字引文、不推算数字、双轴打分。用 [references/extract-spec-template.md](references/extract-spec-template.md) 当 system prompt。
- **L3 聚类**：把跨会议的同主题片段召回到一起（"内容中台"这个主题可能在 5 篇会议都被聊过）。
- **L4 合并**：N 张生料 → 1 张密卡。O 收敛单论断、S 拔到洞察、truth_source 汇聚多源跨会议。**最易被跳过、却最决定质量的一段。**
- **L5 校准**：人工拍板 v=5 卡 → human-confirmed。

详见 [references/extraction-pipeline.md](references/extraction-pipeline.md)。

## 工作流（产出一张高质量卡）

1. **定格**：先确定这张卡是哪个「能力域 × 责任层」格子（不要漫无目的地抽）。
2. **召回**：把所有逐字稿里**与这一格相关**的片段全部召回（跨会议，别只看一篇）。
3. **抽碎片**：用 extract-spec-template 抽出候选节点 + 逐字 truth_source。
4. **拔高（关键）**：对 S 做五层萃取，逼到 L4——写出"这张卡的洞察要捅灭的那个反论是什么"。捅不灭→降 v。
5. **收敛 O**：用"备选淘汰"句式逼出单一最高杠杆最优解。
6. **核数字**：A/O 里每个数字回 truth_source 找逐字出处，找不到就标 `(口语待核)`。
7. **过 7 门**：跑 `scripts/osa_card_quality_gate.py` 打分，看卡在第几关，补到全绿。
8. **校准**：v=5 的卡进人工 human-confirmed 队列。

## 质量门自检脚本

```bash
python3 scripts/osa_card_quality_gate.py --card path/to/card.json
# 或批量
python3 scripts/osa_card_quality_gate.py --batch path/to/cbm-osa.json
```
逐门 pass/fail + 标出卡在第几关 + 给出该格子的合格率。详见脚本头注。

## Guardrails

- 不要把"结构合规"当成"高质量"——O三段式/S五层/A SMART 只是**格式门**，真质量在第 3/4/5 关。
- 不要 fan-out：一篇会议抽一堆卡 ≠ 好。宁可几百段碎片**收敛**成几十张密卡。
- 数字默认存疑：口语里的数字常被夸大，照抄 + 标注，不推算不四舍五入。
- 不要让 AI 单方断言冒充事实：v=5 的卡必须人工校准。

## References

- [references/quality-gates.md](references/quality-gates.md)：七道质量门，每门 pass/fail 范例 + 自检问句
- [references/extraction-pipeline.md](references/extraction-pipeline.md)：六段管道 L0→L5，每段关键动作与常见失真
- [references/extract-spec-template.md](references/extract-spec-template.md)：可复用的 L2 抽取 system prompt 模板（替换成你自己的能力域即可）
- [references/osa-card-schema.md](references/osa-card-schema.md)：OSA 卡 JSON schema 字段定义

## 谱系

- 抽取规范蒸馏自原力OS CBM-OSA 方法论 v1（已脱敏，去除任何机构真实战略数据）。
- L4 洞察闸借自 [os-yuanli-info-5l](https://github.com/moonstachain/os-yuanli-info-5l)（五层萃取）。
- fan-in vs fan-out 反模式来自「沙漏型数据漏斗」审计母题。
- **验真等级：🟡 v0.1 方法已验、脚本 heuristic。** 来自一次真实 n=1 审计（459 张 auto-extract 战略卡倒沙漏现象）的复盘沉淀。
