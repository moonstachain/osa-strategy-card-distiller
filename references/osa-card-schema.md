# OSA 卡 JSON Schema

```jsonc
{
  "title":  "string  // ≤30字，一句话概括这格在做的事",
  "o":      "string  // Objective。战略层用三段式(最优解/备选淘汰/胜出原因)；管控·执行层可单句",
  "s":      "string  // Strategy。五层萃取 L1-L5，战略层必到 L4 洞察；非战略层可 1-3 句",
  "a":      "string  // Action。SMART：[S]动作 [M]指标(数字来自原文) [A]里程碑 [R]依赖 [T]时限",
  "domain": "string  // 能力域(横轴)，简短、优先复用",
  "layer":  "enum    // strategy | control | exec (三责任层，纵轴)",
  "v":      "int 1-5 // 战略价值，5=生死级(稀缺)",
  "m":      "int 1-5 // 成熟度，1=想法 2=有方案 3=在跑 4=跑稳 5=自动化",
  "trust":  "enum    // claude-auto < claude-unilateral < human-confirmed",
  "truth_source": "string[]  // 逐字原文引文数组，每条 ≤40字 + (源文件名)，≥2条、最好跨会议",
  "source_file":  "string    // 来源逐字稿文件名(不含路径)"
}
```

## 派生字段（渲染器算，不手写）
- `p = v × (6 − m)` — 热度/优先级。高 p = 高价值 × 低成熟 = 十倍空间格。

## 字段质量红线
| 字段 | 红线 |
|---|---|
| `o` | 战略层缺"备选淘汰" = 不合格(门2) |
| `s` | 停在 L2/L3、L4 写不出反论 = 不合格(门3，分水岭) |
| `a` | 数字在 truth_source 找不到逐字出处 = 不合格(门4) |
| `truth_source` | 空 / 单条 / 改写过 / 编造 = 不合格(门5)；**必须非空数组** |
| `v` | 全集大量 v=5 = 价值通胀(门6) |
| `trust` | v=5 仍是 claude-auto = 未校准(门7) |

## 三责任层正金字塔（健康度）
```
        strategy   ← 最少(焦点层，Miller 7±2 量级)
       control
      exec          ← 最多(执行底座)
```
strategy > exec = 倒沙漏告警 = fan-out 假节点。
