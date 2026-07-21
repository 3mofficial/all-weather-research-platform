# 全天候量化研究平台

**中文** | [English](README_EN.md)

[![tests](https://github.com/3mofficial/all-weather-research-platform/actions/workflows/tests.yml/badge.svg)](https://github.com/3mofficial/all-weather-research-platform/actions/workflows/tests.yml)
[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

这是一个从零重写的 `research-only（仅研究）` 全天候资产配置展示项目。它用确定性合成数据演示如何把宏观分散思想落成一条白盒、因果、失败关闭、可复现的研究流水线。

> 本仓库与任何雇主、基金产品或实盘账户无关，不包含真实持仓、私有行情、生产参数、业绩材料、交易接口或个人信息。示例结果只验证工程流程，不构成投资建议或收益声明。

## 为什么不是一段普通回测

全天候研究的难点不只是算出一组权重，而是保证每个结论都能回答：数据来自哪里、当时是否可得、权重何时生成、风险约束是否满足、成本如何进入、失败时系统是否停止。

```mermaid
flowchart LR
    A[四类合成宏观状态] --> B[数据质量闸门]
    B -->|通过| C[仅使用历史窗口]
    B -->|失败| X[停止并报错]
    C --> D[风险预算 / 波动率缩放]
    D --> E[权重上下限投影]
    E --> F[Walk-Forward 回测]
    F --> G[换手与交易成本]
    G --> H[证据化结果]
```

## 核心设计

- **白盒宏观结构**：增长与通胀冲击驱动五类虚构资产，载荷完全可读。
- **失败关闭的数据契约**：缺失值、重复日期、错序、列错配、异常收益直接阻断。
- **因果 Walk-Forward**：日期 `t` 的权重只读取 `t` 之前的窗口，测试覆盖未来数据扰动。
- **风险预算配置**：按风险预算除以历史波动率生成原始分配，再投影到有界单纯形。
- **显式摩擦**：调仓换手和基点成本进入每日净收益，不把毛收益当净收益。
- **可复现交付**：固定随机种子、命令行演示、JSON/CSV 产物和持续集成测试。

## 快速开始

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -e .
python -m unittest discover -s tests -v
python -m all_weather_lab.demo --output artifacts
```

确定性演示会写出：

```text
artifacts/
├── demo_weights.csv   # 每日持有权重
├── demo_daily.csv     # 毛收益、换手、成本、净收益与净值
└── demo_summary.json  # 汇总指标及 synthetic_only 来源标记
```

## 代码结构

```text
src/all_weather_lab/
├── config.py       # 显式配置与可行性约束
├── data.py         # 四类宏观状态的合成数据生成器
├── quality.py      # 失败关闭的数据质量契约
├── allocation.py   # 风险预算、权重投影与因果调仓
├── backtest.py     # 成本后的组合核算与指标
└── demo.py         # 可复现命令行入口
tests/              # 确定性、质量闸门、无泄漏与成本测试
```

## 方法边界

这里的“全天候”是公开教学意义上的多资产风险分散框架，不复刻任何机构策略。合成数据无法证明真实市场有效性；接入公开真实数据仍需单独解决数据许可、复权、可得时点、期货换月、流动性、税费、交易容量和样本外验证。

AI 可辅助工程、测试和研究整理，但不是策略大脑，也不拥有任何自动晋级或交易决策权。

## 许可证

MIT
