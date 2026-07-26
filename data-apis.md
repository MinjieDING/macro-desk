# 常用数据接口

优先使用 [`meshare`](https://pypi.org/project/meshare/)。没有安装、或接口失败时，仍按模板写结构，数字处标 `【待核实】`。

## 安装

```bash
pip install meshare
```

## 常见映射

| 任务 | 推荐接口 | 备注 |
|---|---|---|
| GDP | `ms.macro_china_gdp()` / `ms.macro_china_gdp_yearly()` | 季度/年度 |
| CPI | `ms.macro_china_cpi()` / `ms.macro_china_cpi_monthly()` | 通胀点评 |
| PPI | `ms.macro_china_ppi()` / `ms.macro_china_ppi_yearly()` | 通胀点评 |
| 官方制造业 PMI | `ms.macro_china_pmi()` / `ms.macro_china_pmi_yearly()` | 月初景气 |
| 非制造业 PMI | `ms.macro_china_non_man_pmi()` | 月初景气 |
| 财新 PMI | `ms.macro_china_cx_pmi_yearly()` | 可选补充 |
| 财新服务业 PMI | `ms.macro_china_cx_services_pmi_yearly()` | 可选补充 |
| 出口同比 | `ms.macro_china_exports_yoy()` | 外贸 |
| 进口同比 | `ms.macro_china_imports_yoy()` | 外贸 |
| 贸易差额 | `ms.macro_china_trade_balance()` | 外贸 |
| 工业增加值 | `ms.macro_china_industrial_production_yoy()` / `ms.macro_china_gyzjz()` | 供给 |
| 固投 | `ms.macro_china_gdzctz()` | 投资 |
| 社融 | `ms.macro_china_shrzgm()` / `ms.macro_china_new_financial_credit()` | 金融 |
| M2 / 货币供应 | `ms.macro_china_m2_yearly()` / `ms.macro_china_money_supply()` | 货币 |
| LPR | `ms.macro_china_lpr()` | 利率 |
| 外汇储备 | `ms.macro_china_fx_reserves_yearly()` | 外汇 |
| 制造业投资 | `ms.macro_china_manufacturing_invest()` | 投资结构 |
| 基建投资 | `ms.macro_china_infra_invest()` | 投资结构 |
| 房地产投资 | `ms.macro_china_real_estate_invest()` | 地产 |
| 商品房销售 | `ms.macro_china_commodity_house_sales()` | 地产 |

## 取数原则

1. 先取最近几期，确认列名和单位
2. 点评时优先写：今值、前值、同比/环比、结构亮点
3. 取数失败不要自行补数，标 `【待核实】`
4. 在运行摘要中记录用了哪些接口、哪些失败
