# Macro Desk Agent（问答入口）

网页聊天入口，把 macro-desk 技能流程做成可点击、可提问的 Agent。

## 启动

```powershell
cd "d:\A_Topics\202605_07_宏观数据库\macro-desk-agent\backend"
pip install -r requirements.txt
# 可选：pip install meshare
uvicorn app:app --reload --host 127.0.0.1 --port 8787
```

浏览器打开：http://127.0.0.1:8787/

## 能问什么

- `今日宏观`
- `写 CPI 点评` / `写 PMI 点评` / `写社融点评`
- `写经济数据预览`
- `写本周宏观周报`
- `看看今天要不要写时评`
- `as-of 2026-06-15` 指定观测日

## 落盘

勾选「落盘到 AI草稿」后，文件写入：

```text
宏观研究工作计划/AI草稿/YYYY-MM-DD/
```

可用环境变量覆盖：

```powershell
$env:MACRO_DESK_OUT = "D:\path\to\AI草稿"
```

## 目录

```text
macro-desk-agent/
├── backend/
│   ├── app.py
│   ├── agent.py
│   ├── intent.py
│   ├── calendar_jobs.py
│   ├── data_fetch.py
│   ├── draft.py
│   └── requirements.txt
└── web/
    ├── index.html
    ├── app.js
    └── styles.css
```

## 说明

- 这是本地可运行的 Agent 入口，不是桌面 App
- 当前版本用日历启发式 + 模板起草；取数优先 meshare，失败标【待核实】
- 主题时评默认保守（先做门槛判断）
- 仅供研究学习，不构成投资建议
