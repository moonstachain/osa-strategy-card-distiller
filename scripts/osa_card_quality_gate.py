#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""osa_card_quality_gate.py — OSA 卡七道质量门 heuristic 自检

对一张/一批 OSA 卡逐门打分，标出卡在第几关，给出该集合的合格率。
heuristic = 正则/结构启发式，**不替代人工判断**(尤其门3洞察、门5互证)，但能挡住绝大多数生料卡。

用法:
  python3 osa_card_quality_gate.py --card card.json      # 单卡(JSON 对象)
  python3 osa_card_quality_gate.py --batch cbm.json       # 批量(含 nodes[] 的文件)
  python3 osa_card_quality_gate.py --batch cbm.json --layer strategy   # 只看战略层

七门见 references/quality-gates.md。
"""
import argparse, json, re, sys
from pathlib import Path

NUM_RE = re.compile(r'\d[\d,\.]*\s*(?:亿|万|千|百|%|倍|元|人|天|月|年|w|k|x|倍)?', re.I)
RAW_NUM_RE = re.compile(r'\d[\d,\.]{0,}')


def _txt(card, *keys):
    s = ''
    for k in keys:
        v = card.get(k, '')
        if isinstance(v, list):
            v = ' '.join(json.dumps(x, ensure_ascii=False) if not isinstance(x, str) else x for x in v)
        s += ' ' + str(v)
    return s


def _truth_join(card):
    ts = card.get('truth_source', [])
    if not isinstance(ts, list):
        return '', 0, set()
    parts, files = [], set()
    for t in ts:
        if isinstance(t, dict):
            parts.append(str(t.get('body', '')) + ' ' + str(t.get('file', '')))
            if t.get('file'):
                files.add(str(t.get('file')))
        else:
            parts.append(str(t))
            m = re.search(r'\(([^)]+\.md[^)]*)\)', str(t))
            if m:
                files.add(m.group(1))
    return ' '.join(parts), len([x for x in ts if x]), files


def gate_check(card):
    layer = card.get('layer', '')
    is_strategy = layer == 'strategy'
    o = str(card.get('o', '') or '')
    s = str(card.get('s', '') or '')
    a = str(card.get('a', '') or '')
    v = card.get('v'); m = card.get('m')
    trust = card.get('trust', '')
    ts_text, ts_n, ts_files = _truth_join(card)

    res = {}

    # 门1 单格单论断: O 第一段(全局最优解句)不应塞多个并列大动作
    head = re.split(r'备选淘汰|\n', o)[0]
    res['1_单论断'] = not (head.count('+') >= 3 or head.count('、') >= 4)

    # 门2 备选淘汰(仅战略层强制)
    if is_strategy:
        res['2_备选淘汰'] = bool(re.search(r'备选淘汰|淘汰|胜出原因|为什么.*(杠杆|最优)', o)) and ('(a)' in o or 'a)' in o or '；' in o or ';' in o)
    else:
        res['2_备选淘汰'] = True  # 非战略层放宽

    # 门3 S 爬到 L4/L5 (分水岭): 必须出现 L4/L5 标记 + 洞察特征词(捅灭性表述)
    has_layer_marks = bool(re.search(r'L4', s)) and bool(re.search(r'L4|L5', s))
    insight_signal = bool(re.search(r'捅灭|而非|不是.*而是|上限|本质|真相|反论|悖论|→\s*所以|因此.*=', s))
    if is_strategy:
        res['3_S到L4洞察'] = has_layer_marks and insight_signal
    else:
        res['3_S到L4洞察'] = len(s.strip()) >= 10  # 非战略层只要有实质策略

    # 门4 数字来自原文: a/o 里的数字应能在 truth_source 找到
    claimed = set(RAW_NUM_RE.findall(a + ' ' + o))
    claimed = {c for c in claimed if len(c.replace('.', '').replace(',', '')) >= 1}
    if not claimed:
        res['4_数字有据'] = True
    else:
        ts_nums = set(RAW_NUM_RE.findall(ts_text))
        hit = sum(1 for c in claimed if c in ts_text or c in ts_nums)
        # 至少一半数字能在引文找到，或显式标注"待核"
        res['4_数字有据'] = (hit >= max(1, len(claimed) // 2)) or ('待核' in a + o)

    # 门5 多源跨会议: truth_source >=2 且非空; 战略层最好 >=2 且跨文件
    if is_strategy:
        res['5_多源互证'] = ts_n >= 2
    else:
        res['5_多源互证'] = ts_n >= 1

    # 门6 双轴定位: v/m 是 1-5 整数
    res['6_双轴有效'] = isinstance(v, int) and isinstance(m, int) and 1 <= v <= 5 and 1 <= m <= 5

    # 门7 trust 校准: v=5 必须 human-confirmed
    if v == 5:
        res['7_trust校准'] = trust == 'human-confirmed'
    else:
        res['7_trust校准'] = trust in ('human-confirmed', 'claude-unilateral', 'claude-auto') and bool(trust)

    passed = sum(1 for x in res.values() if x)
    stuck = next((k for k, ok in res.items() if not ok), None)
    grade = '高质量' if passed == 7 else ('格式合格' if all(res[k] for k in ('1_单论断', '2_备选淘汰', '3_S到L4洞察')) else '生料卡')
    return {'gates': res, 'passed': passed, 'stuck_at': stuck, 'grade': grade}


def fmt_card(card, r):
    print(f"  [{r['grade']}] {r['passed']}/7  {card.get('title','(无标题)')[:34]}  (layer={card.get('layer')}, v={card.get('v')})")
    if r['passed'] < 7:
        fails = [k for k, ok in r['gates'].items() if not ok]
        print(f"      ✗ 卡在: {', '.join(fails)}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--card'); ap.add_argument('--batch'); ap.add_argument('--layer')
    args = ap.parse_args()

    if args.card:
        card = json.load(open(args.card, encoding='utf-8'))
        r = gate_check(card)
        fmt_card(card, r)
        print(json.dumps(r, ensure_ascii=False, indent=2))
        return

    if args.batch:
        d = json.load(open(args.batch, encoding='utf-8'))
        nodes = d.get('nodes', d) if isinstance(d, dict) else d
        if args.layer:
            nodes = [n for n in nodes if n.get('layer') == args.layer]
        results = [(n, gate_check(n)) for n in nodes]
        hq = sum(1 for _, r in results if r['passed'] == 7)
        fmt = sum(1 for _, r in results if r['grade'] == '格式合格')
        raw = sum(1 for _, r in results if r['grade'] == '生料卡')
        # 卡点分布
        from collections import Counter
        stuck = Counter(r['stuck_at'] for _, r in results if r['stuck_at'])
        print(f"=== {len(results)} 张卡{f' (layer={args.layer})' if args.layer else ''} ===")
        print(f"  高质量(7/7): {hq}  ·  格式合格: {fmt}  ·  生料卡: {raw}")
        print(f"  合格率: {hq/len(results)*100:.1f}%" if results else "  无卡")
        print("  最常卡在: " + ', '.join(f'{k}×{c}' for k, c in stuck.most_common(4)))
        print("\n  前 10 张明细:")
        for n, r in results[:10]:
            fmt_card(n, r)
        return

    ap.print_help()


if __name__ == '__main__':
    main()
