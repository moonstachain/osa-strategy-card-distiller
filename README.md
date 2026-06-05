# osa-strategy-card-distiller

**逐字稿 → 一张高战略品质的 OSA 卡。** 一个 Claude / Codex Agent Skill。

> OSA = **O**bjective × **S**trategy × **A**ction，沿 *能力域(横轴) × 三责任层(战略/管控/执行)* 矩阵铺开，一格一卡。

## 核心洞察

> **一张高质量 OSA 卡，不是从「一篇逐字稿」里"抽"出来的，而是从「多篇逐字稿」里"收敛"出来、再被"拔高"、最后被"校准"出来的。**
>
> 抽取只占质量的 ~20%（L1碎片→L2特征）。真正的高质量 = **收敛(fan-in) × 拔高(L3→L4 洞察) × 校准(trust)**，而绝大多数管道恰恰跳过这三步——症状就是「倒沙漏」：战略卡比执行卡还多，几百张 AI 自说自话的生料卡。

## 这个 skill 给你什么

1. **七道质量门** — 把"高质量"钉成可验收的尺（单论断 / 备选淘汰 / S到L4洞察 / 数字有据 / 多源互证 / 双轴定位 / trust校准）。
2. **六段萃取管道** — L0原料→L1逐字稿→L2抽碎片→L3跨会议聚类→L4合并密卡→L5人工校准。
3. **可复用抽取 prompt 模板** — 替换你自己的能力域即可用。
4. **质量门自检脚本** — `osa_card_quality_gate.py` 对任意卡/批量逐门打分，标出卡在第几关。

## 快速开始

```bash
# 单卡体检
python3 scripts/osa_card_quality_gate.py --card your-card.json
# 批量(含 nodes[] 的文件) + 只看战略层
python3 scripts/osa_card_quality_gate.py --batch your-cbm.json --layer strategy
```

读 [SKILL.md](SKILL.md) 看完整方法；[references/](references/) 有每道质量门的 pass/fail 范例、六段管道详解、抽取模板、schema。

## 适用场景

面向有**大量会议逐字稿 / 聊天主字稿 / 走动式办公口语记录**的创业者、CEO、战略团队——想把口语沉淀成"能一眼看懂、能复核、能交接"的战略卡。

## 谱系 & 验真

- L4 洞察闸借自 [os-yuanli-info-5l](https://github.com/moonstachain/os-yuanli-info-5l)（五层萃取）。
- 方法蒸馏自原力OS CBM-OSA 方法论 v1（**已脱敏**，不含任何机构真实战略数据）。
- 🟡 v0.1：方法已验、脚本 heuristic。源自一次真实 n=1 审计复盘（587 张战略卡仅 0.3% 过 7 门，头号卡点 = 停在 L3 上不去 L4 洞察）。

## License

MIT
