# Macro Desk

Cursor Agent Skill：按中国宏观数据发布节奏，自动起草：

1. 数据预览 / 数据点评
2. 主题时评（先判断该不该写）
3. 国内宏观周报

这是给 Cursor Agent 用的 **Skill（说明书）**，不是独立应用程序。Agent 读 `SKILL.md` 后按流程取数、写稿、落盘。

## 功能

| 产物 | 何时写 |
|---|---|
| 数据预览 | 发布前 3–7 天 |
| 数据点评 | 当天有明确发布 |
| 主题时评 | 新闻扫描后通过门槛（≥2 条） |
| 宏观周报 | 周一，或用户明确要求 |

取数优先用 [`meshare`](https://pypi.org/project/meshare/)；失败则标 `【待核实】`，不编造数字。

## 样本展厅

按体裁分类的宏观研究样本站（样本期：2025年6月～2026年7月初）：

- 仓库内路径：[`showcase/`](./showcase/)
- 在线预览（启用 Pages 后）：https://minjieding.github.io/macro-desk/showcase/

这是 macro-desk 技能的工作样例。

## 问答 Agent 入口

本地网页聊天入口（需启动后端）：见本仓库 [`agent/`](./agent/)。

```powershell
cd agent\backend
pip install -r requirements.txt
uvicorn app:app --reload --host 127.0.0.1 --port 8787
```

打开 http://127.0.0.1:8787/ ，可直接问「今日宏观」「写 CPI 点评」。

## 快速安装

### 方式 A：克隆后拷到全局 skills

```bash
git clone https://github.com/MinjieDING/macro-desk.git
mkdir -p ~/.cursor/skills
cp -R macro-desk ~/.cursor/skills/macro-desk
```

Windows PowerShell：

```powershell
git clone https://github.com/MinjieDING/macro-desk.git
New-Item -ItemType Directory -Force -Path "$HOME\.cursor\skills" | Out-Null
Copy-Item -Recurse -Force .\macro-desk "$HOME\.cursor\skills\macro-desk"
```

安装后路径应为：

```text
~/.cursor/skills/macro-desk/SKILL.md
```

### 方式 B：放进某个项目

```text
your-project/.cursor/skills/macro-desk/
```

## 用法

在 Cursor Agent 对话里说：

```text
按 macro-desk 跑今日宏观
```

其他触发：

```text
写本周宏观周报
写 CPI 点评
看看今天要不要写主题时评
```

## 依赖

- 可选：[`meshare`](https://pypi.org/project/meshare/)
  ```bash
  pip install meshare
  ```
- 没有 `meshare` 时仍按模板输出结构，数字处标 `【待核实】`
- 新闻扫描依赖 Agent 环境是否具备网页搜索

## 默认输出

```text
{project_root}/宏观研究工作计划/AI草稿/YYYY-MM-DD/
  00-运行摘要.md
  01-数据预览-{主题}.md
  02-数据点评-{主题}.md
  03-主题时评-{短标题}.md
  04-宏观周报-{YYYYMMDD}.md
```

没有对应任务不会创建空文件。

## 仓库结构

```text
macro-desk/
├── SKILL.md
├── calendar.md
├── data-apis.md
├── style.md
├── templates/
├── examples/
├── showcase/                # 合并改写样本展厅（静态站）
├── CONTRIBUTING.md
├── LICENSE
└── README.md
```

## 免责声明

本 Skill 只用于生成研究学习用途的 AI 草稿，不构成投资建议，也不代表任何券商观点。产出须人工审阅后再使用。

## License

[MIT](LICENSE)

