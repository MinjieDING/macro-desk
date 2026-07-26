# -*- coding: utf-8 -*-
"""Intent parsing for Macro Desk agent chat."""
from __future__ import annotations

import re
from dataclasses import dataclass
from datetime import date, datetime
from zoneinfo import ZoneInfo

TZ = ZoneInfo("Asia/Shanghai")


@dataclass
class Intent:
    kind: str  # today | comment | preview | weekly | thematic | help | unknown
    topic: str | None = None
    as_of: date | None = None
    raw: str = ""


TOPIC_MAP = [
    ("通胀", re.compile(r"通胀|CPI|PPI", re.I)),
    ("景气PMI", re.compile(r"PMI|景气", re.I)),
    ("金融社融", re.compile(r"社融|信贷|金融数据|M2|货币", re.I)),
    ("进出口", re.compile(r"进出口|出口|进口|外贸|海关", re.I)),
    ("经济活动", re.compile(r"经济数据|工业|固投|社零|GDP|经济活动", re.I)),
    ("财政", re.compile(r"财政", re.I)),
    ("工企利润", re.compile(r"利润|工企", re.I)),
]


def parse_as_of(text: str) -> date | None:
    m = re.search(r"as-?of\s*(\d{4}-\d{2}-\d{2})", text, re.I)
    if m:
        return date.fromisoformat(m.group(1))
    m = re.search(r"(20\d{2})[年\-/](\d{1,2})[月\-/](\d{1,2})", text)
    if m:
        return date(int(m.group(1)), int(m.group(2)), int(m.group(3)))
    return None


def detect_topic(text: str) -> str | None:
    for name, pat in TOPIC_MAP:
        if pat.search(text):
            return name
    return None


def parse_intent(text: str) -> Intent:
    raw = (text or "").strip()
    as_of = parse_as_of(raw) or datetime.now(TZ).date()
    topic = detect_topic(raw)
    lower = raw.lower()

    if re.search(r"帮助|怎么用|help|\?", raw) and len(raw) < 20:
        return Intent("help", as_of=as_of, raw=raw)

    if re.search(r"今日宏观|跑\s*macro|macro\s*desk|今天写什么|跑一遍", raw, re.I):
        return Intent("today", topic=topic, as_of=as_of, raw=raw)

    if re.search(r"周报", raw):
        return Intent("weekly", topic=topic, as_of=as_of, raw=raw)

    if re.search(r"时评|主题", raw):
        return Intent("thematic", topic=topic, as_of=as_of, raw=raw)

    if re.search(r"预览|前瞻", raw):
        return Intent("preview", topic=topic or "经济活动", as_of=as_of, raw=raw)

    if re.search(r"点评|评论", raw) or topic:
        return Intent("comment", topic=topic or "经济活动", as_of=as_of, raw=raw)

    if "macro" in lower:
        return Intent("today", as_of=as_of, raw=raw)

    return Intent("unknown", topic=topic, as_of=as_of, raw=raw)
