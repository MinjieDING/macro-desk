# -*- coding: utf-8 -*-
"""Simple China macro release calendar heuristics."""
from __future__ import annotations

from dataclasses import dataclass
from datetime import date


@dataclass
class Job:
    kind: str  # comment | preview | weekly
    topic: str
    reason: str


def infer_jobs(as_of: date, force_weekly: bool = False) -> list[Job]:
    d = as_of.day
    jobs: list[Job] = []

    # PMI window
    if d in (1, 2, 30, 31):
        jobs.append(Job("comment", "景气PMI", "月初景气数据窗口"))
    elif d >= 27:
        jobs.append(Job("preview", "景气PMI", "临近 PMI 发布"))

    # Trade + CPI early month
    if 7 <= d <= 12:
        jobs.append(Job("comment", "进出口", "上旬外贸数据窗口"))
        if 9 <= d <= 11:
            jobs.append(Job("comment", "通胀", "CPI/PPI 常见发布窗口"))

    # Credit mid-month
    if 10 <= d <= 15:
        jobs.append(Job("comment", "金融社融", "社融/信贷常见窗口"))

    # Activity mid-month
    if 12 <= d <= 17:
        jobs.append(Job("comment", "经济活动", "工业/固投/社零常见窗口"))
    elif 5 <= d <= 11:
        jobs.append(Job("preview", "经济活动", "临近月度经济数据"))

    # Fiscal
    if 18 <= d <= 25:
        jobs.append(Job("comment", "财政", "财政数据常见窗口"))

    # Industrial profits
    if 27 <= d <= 29:
        jobs.append(Job("comment", "工企利润", "工企利润常见窗口"))

    # Weekly on Monday
    if as_of.weekday() == 0 or force_weekly:
        jobs.append(Job("weekly", "国内宏观", "周一周报节奏" if as_of.weekday() == 0 else "用户要求周报"))

    # de-dup by (kind, topic)
    seen = set()
    out = []
    for j in jobs:
        key = (j.kind, j.topic)
        if key in seen:
            continue
        seen.add(key)
        out.append(j)
    return out
