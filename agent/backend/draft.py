# -*- coding: utf-8 -*-
"""Draft generators in Macro Desk style."""
from __future__ import annotations

from datetime import date
from typing import Any


def _figures_block(fetch: dict[str, Any]) -> list[str]:
    if fetch.get("ok") and fetch.get("figures"):
        return [str(x)[:120] for x in fetch["figures"][:4]]
    return ["【待核实】本期读数尚未取到或接口失败"]


def draft_comment(topic: str, as_of: date, fetch: dict[str, Any]) -> dict[str, str]:
    figs = _figures_block(fetch)
    title = f"{as_of.strftime('%Y-%m')} 中国{topic}数据点评"
    body = f"""# {title}

> AI 草稿 · 待人审 · 截至 {as_of.isoformat()}

## 核心结论（一句话）

{topic}落地后，先看总量读数，再拆结构与政策含义；取数未完整处已标【待核实】。

## 数据要点

| 指标 | 本期 | 上期 | 同比/环比 | 备注 |
|---|---:|---:|---:|---|
| {topic} | 【待核实】 | 【待核实】 | 【待核实】 | 见下方线索 |

### 读数线索
""" + "\n".join(f"- {x}" for x in figs) + f"""

## 结构拆解

1. 总量：关注同比与环比是否同向。
2. 结构：价格 / 外需 / 信用分项是否分化。
3. 与政策衔接：读数是否改变松紧判断。

## 含义与主线

- 对增长：【待核实】
- 对通胀/价格：【待核实】
- 对信用/政策：【待核实】

## 接下来看什么

- 下一期{topic}斜率是否延续
- 高频与政策表态是否验证
- 市场定价是否出现背离

## 风险与缺口

- 【待核实】缺失数据或未确认口径
- 风险：单一读数被过度外推

## 来源

- meshare / 日历启发式 · 观测日 {as_of.isoformat()}
"""
    if fetch.get("errors"):
        body += "\n### 取数记录\n" + "\n".join(f"- {e}" for e in fetch["errors"])
    return {"title": title, "filename": f"02-数据点评-{topic}.md", "content": body}


def draft_preview(topic: str, as_of: date, fetch: dict[str, Any]) -> dict[str, str]:
    figs = _figures_block(fetch)
    title = f"{as_of.strftime('%Y-%m')} 中国{topic}数据预览"
    body = f"""# {title}

> AI 草稿 · 待人审 · 截至 {as_of.isoformat()}

## 核心判断（一句话）

临近{topic}公布窗口，先给方向性预判；以结构线索为主，不赌单一时点。

## 预期与关注点

| 指标 | 预期/区间 | 依据 | 关注点 |
|---|---|---|---|
| {topic} | 【待核实】 | 高频/上月线索 | 斜率与结构 |

### 已有线索
""" + "\n".join(f"- {x}" for x in figs) + f"""

## 若超预期 / 若不及预期

- 超预期：增长/通胀/政策含义【待核实】
- 不及预期：含义【待核实】

## 数据缺口

- 【待核实】

## 来源

- meshare / 日历启发式 · 观测日 {as_of.isoformat()}
"""
    return {"title": title, "filename": f"01-数据预览-{topic}.md", "content": body}


def draft_weekly(as_of: date) -> dict[str, str]:
    title = f"宏观周报（国内）｜{as_of.isoformat()}"
    body = f"""# {title}

> AI 草稿 · 待人审 · 覆盖本周

## 本周主线（一句话）

国内宏观叙事仍围绕数据落地、政策节奏与外需扰动展开。

## 一、数据回顾

| 日期 | 数据 | 读数要点 | 含义 |
|---|---|---|---|
| {as_of.isoformat()} | 【待核实】 | 【待核实】 | 【待核实】 |

## 二、政策与事件

- 【待核实】本周政策与会议节点

## 三、市场速览（可选，极简）

- 利率/汇率/大宗：仅保留与宏观叙事相关的一句【待核实】

## 四、下周日历与预判

| 日期 | 事项 | 关注点 |
|---|---|---|
| 【待核实】 | 【待核实】 | 【待核实】 |

## 五、研究待办

- [ ] 预览/点评草稿
- [ ] 专题线索

## 来源与缺口

- 数据：日历启发式
- 【待核实】
"""
    return {
        "title": title,
        "filename": f"04-宏观周报-{as_of.strftime('%Y%m%d')}.md",
        "content": body,
    }


def draft_thematic_gate(as_of: date, user_hint: str) -> dict[str, str]:
    title = f"主题时评门槛判断｜{as_of.isoformat()}"
    body = f"""# {title}

> AI 草稿 · 待人审

## 用户线索

{user_hint or '（未提供额外新闻线索）'}

## 门槛（需至少 2 条）

- [ ] 改变增长/通胀/外需/信用叙事
- [ ] 影响政策松紧判断
- [ ] 市场已有明显定价反应或分歧
- [ ] 可映射分析框架

## 结论

主题时评：今日不写  
原因：网页入口默认保守；请补充新闻要点并明确勾选门槛后再生成正文。

## 若要继续

请回复例如：「写时评：油价冲击，门槛1和3」或在 Cursor 中按 macro-desk 完整跑新闻扫描。
"""
    return {"title": title, "filename": "03-主题时评-门槛判断.md", "content": body}


def draft_run_summary(as_of: date, jobs: list[str], notes: list[str]) -> dict[str, str]:
    body = f"""# Macro Desk 运行摘要｜{as_of.isoformat()}

## 今日任务

""" + "\n".join(f"- {j}" for j in jobs or ["（无强制任务）"]) + """

## 取数结果

""" + "\n".join(f"- {n}" for n in notes or ["无"]) + """

## 输出文件

见同目录其余草稿。
"""
    return {"title": f"运行摘要｜{as_of.isoformat()}", "filename": "00-运行摘要.md", "content": body}
