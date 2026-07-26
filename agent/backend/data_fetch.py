# -*- coding: utf-8 -*-
"""Optional meshare data pull; never invent numbers."""
from __future__ import annotations

from typing import Any


TOPIC_APIS = {
    "通胀": ["macro_china_cpi_monthly", "macro_china_ppi_yearly"],
    "景气PMI": ["macro_china_pmi_yearly", "macro_china_non_man_pmi"],
    "金融社融": ["macro_china_shrzgm", "macro_china_m2_yearly"],
    "进出口": ["macro_china_exports_yoy", "macro_china_imports_yoy"],
    "经济活动": [
        "macro_china_industrial_production_yoy",
        "macro_china_gdzctz",
    ],
    "财政": [],
    "工企利润": [],
}


def _tail_text(df, n: int = 3) -> str:
    try:
        return df.tail(n).to_string(index=False)
    except Exception:
        return str(df)[-800:]


def fetch_topic(topic: str) -> dict[str, Any]:
    result: dict[str, Any] = {
        "topic": topic,
        "ok": False,
        "snippets": [],
        "errors": [],
        "figures": [],
    }
    try:
        import meshare as ms
    except Exception as e:
        result["errors"].append(f"meshare 不可用：{e}")
        return result

    apis = TOPIC_APIS.get(topic, [])
    if not apis:
        result["errors"].append("该主题暂无默认接口映射")
        return result

    for name in apis:
        fn = getattr(ms, name, None)
        if fn is None:
            result["errors"].append(f"无接口 {name}")
            continue
        try:
            df = fn()
            result["snippets"].append({"api": name, "tail": _tail_text(df)})
            # try extract last numeric-ish row as figure hints
            try:
                last = df.tail(1)
                result["figures"].append(f"{name}: {last.to_dict('records')[0]}")
            except Exception:
                pass
            result["ok"] = True
        except Exception as e:
            result["errors"].append(f"{name} 失败：{e}")
    return result
