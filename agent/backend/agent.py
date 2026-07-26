# -*- coding: utf-8 -*-
"""Macro Desk agent orchestration for chat API."""
from __future__ import annotations

import os
from dataclasses import asdict
from datetime import date
from pathlib import Path
from typing import Any

from calendar_jobs import infer_jobs
from data_fetch import fetch_topic
from draft import (
    draft_comment,
    draft_preview,
    draft_run_summary,
    draft_thematic_gate,
    draft_weekly,
)
from intent import Intent, parse_intent

DEFAULT_OUT = Path(
    os.environ.get(
        "MACRO_DESK_OUT",
        r"d:\A_Topics\202605_07_宏观数据库\宏观研究工作计划\AI草稿",
    )
)

HELP = """我是 **Macro Desk** 网页入口。可以这样问：

- `今日宏观` / `跑 macro-desk`
- `写 CPI 点评` / `写 PMI 点评` / `写社融点评`
- `写经济数据预览`
- `写本周宏观周报`
- `看看今天要不要写时评`
- 可加日期：`as-of 2026-06-15`

默认按中国宏观日历启发式选题，优先用 meshare 取数；取不到会标【待核实】。
"""


def _save_docs(as_of: date, docs: list[dict[str, str]], save: bool) -> list[str]:
    if not save:
        return []
    folder = DEFAULT_OUT / as_of.isoformat()
    folder.mkdir(parents=True, exist_ok=True)
    paths = []
    for doc in docs:
        path = folder / doc["filename"]
        path.write_text(doc["content"], encoding="utf-8")
        paths.append(str(path))
    return paths


def run_agent(message: str, save: bool = True) -> dict[str, Any]:
    intent = parse_intent(message)
    as_of = intent.as_of or date.today()
    docs: list[dict[str, str]] = []
    notes: list[str] = []
    job_labels: list[str] = []
    reply_parts: list[str] = []

    if intent.kind == "help":
        return {
            "intent": asdict(intent),
            "reply_markdown": HELP,
            "documents": [],
            "saved_paths": [],
        }

    if intent.kind == "unknown":
        return {
            "intent": asdict(intent),
            "reply_markdown": "还没识别到明确任务。\n\n" + HELP,
            "documents": [],
            "saved_paths": [],
        }

    if intent.kind == "thematic":
        doc = draft_thematic_gate(as_of, intent.raw)
        docs.append(doc)
        job_labels.append("主题时评门槛判断")
        reply_parts.append("已完成主题时评门槛判断（默认保守，今日不写正文）。")

    elif intent.kind == "weekly":
        docs.append(draft_weekly(as_of))
        job_labels.append("国内宏观周报")
        reply_parts.append("已起草国内宏观周报骨架。")

    elif intent.kind in {"comment", "preview"}:
        topic = intent.topic or "经济活动"
        fetch = fetch_topic(topic)
        notes.append(
            f"{topic}：{'取数成功' if fetch.get('ok') else '取数失败/缺失'}；"
            + ("；".join(fetch.get("errors") or []) or "无报错")
        )
        if intent.kind == "preview":
            docs.append(draft_preview(topic, as_of, fetch))
            job_labels.append(f"数据预览：{topic}")
        else:
            docs.append(draft_comment(topic, as_of, fetch))
            job_labels.append(f"数据点评：{topic}")
        reply_parts.append(f"已起草「{topic}」{'预览' if intent.kind == 'preview' else '点评'}。")

    elif intent.kind == "today":
        jobs = infer_jobs(as_of, force_weekly=False)
        if not jobs:
            reply_parts.append("按日历启发式，今日无强制数据节点；仅生成运行摘要。")
        for job in jobs:
            job_labels.append(f"{job.kind}:{job.topic}（{job.reason}）")
            if job.kind == "weekly":
                docs.append(draft_weekly(as_of))
                continue
            fetch = fetch_topic(job.topic)
            notes.append(
                f"{job.topic}：{'取数成功' if fetch.get('ok') else '取数失败/缺失'}"
            )
            if job.kind == "preview":
                docs.append(draft_preview(job.topic, as_of, fetch))
            else:
                docs.append(draft_comment(job.topic, as_of, fetch))
        # thematic gate always logged for today runs
        docs.append(draft_thematic_gate(as_of, "今日宏观默认扫描：无额外用户新闻线索"))
        job_labels.append("主题时评：今日不写（默认）")
        reply_parts.append(
            f"已按 {as_of.isoformat()} 跑完今日流程，共生成 {len(docs)} 份草稿骨架。"
        )

    docs.insert(0, draft_run_summary(as_of, job_labels, notes))
    saved = _save_docs(as_of, docs, save=save)

    # Build chat reply: summary + first non-summary excerpt
    reply = [
        f"**Macro Desk · {as_of.isoformat()}**",
        "",
        *reply_parts,
        "",
        "### 任务清单",
        *[f"- {x}" for x in job_labels],
    ]
    if saved:
        reply += ["", "### 已落盘", *[f"- `{p}`" for p in saved]]
    else:
        reply += ["", "_未落盘（save=false）_"]

    # include main draft preview
    main = next((d for d in docs if not d["filename"].startswith("00-")), docs[0])
    reply += ["", f"### 预览：{main['title']}", "", main["content"][:1800]]
    if len(main["content"]) > 1800:
        reply.append("\n…（正文已截断，完整内容见落盘文件或 documents）")

    return {
        "intent": {
            "kind": intent.kind,
            "topic": intent.topic,
            "as_of": as_of.isoformat(),
            "raw": intent.raw,
        },
        "reply_markdown": "\n".join(reply),
        "documents": docs,
        "saved_paths": saved,
    }
