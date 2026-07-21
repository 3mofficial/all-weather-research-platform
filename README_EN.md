# All-Weather Quant Research Platform

[中文](README.md) | **English**

[![tests](https://github.com/3mofficial/all-weather-research-platform/actions/workflows/tests.yml/badge.svg)](https://github.com/3mofficial/all-weather-research-platform/actions/workflows/tests.yml)
[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

This is a clean-room, `research-only` all-weather allocation showcase. It uses deterministic synthetic data to demonstrate a white-box, causal, fail-closed, and reproducible research pipeline.

> This repository is independent of any employer, fund product, or live account. It contains no real holdings, private market data, production parameters, performance material, trading connectivity, or personal information. Demo results validate the engineering path only; they are not investment advice or a return claim.

## More than a backtest snippet

The hard part of all-weather research is not merely producing weights. Every output should make its data lineage, information timing, decision time, constraints, costs, and failure semantics inspectable.

```mermaid
flowchart LR
    A[Four synthetic macro regimes] --> B[Data-quality gate]
    B -->|pass| C[Trailing history only]
    B -->|fail| X[Stop with an error]
    C --> D[Risk budget / volatility scaling]
    D --> E[Bounded-simplex projection]
    E --> F[Walk-forward backtest]
    F --> G[Turnover and costs]
    G --> H[Evidence artifacts]
```

## Core design

- **White-box macro structure**: growth and inflation shocks drive five fictional assets through readable loadings.
- **Fail-closed data contract**: missing values, duplicates, unsorted dates, schema mismatch, or extreme returns stop the run.
- **Causal walk-forward loop**: weights for date `t` use observations strictly before `t`; tests perturb future data to guard the boundary.
- **Risk-budget allocation**: raw scores equal risk budget divided by trailing volatility, followed by a bounded-simplex projection.
- **Explicit frictions**: turnover and basis-point costs reduce daily net returns.
- **Reproducible delivery**: fixed random seed, CLI demo, JSON/CSV artifacts, and continuous integration tests.

## Quick start

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -e .
python -m unittest discover -s tests -v
python -m all_weather_lab.demo --output artifacts
```

The deterministic demo writes:

```text
artifacts/
├── demo_weights.csv
├── demo_daily.csv
└── demo_summary.json
```

## Layout

```text
src/all_weather_lab/
├── config.py       # explicit configuration and feasibility checks
├── data.py         # four-regime synthetic generator
├── quality.py      # fail-closed data contract
├── allocation.py   # risk budgets, projection, and causal rebalancing
├── backtest.py     # cost-aware accounting and metrics
└── demo.py         # reproducible CLI entrypoint
tests/              # determinism, quality, no-leakage, and cost tests
```

## Research boundary

"All-weather" here means a public, educational multi-asset diversification framework. It does not reconstruct any institutional strategy. Synthetic data cannot establish real-market validity. A real public-data extension would still require separate work on licensing, adjustments, point-in-time availability, futures rolls, liquidity, taxes, capacity, and out-of-sample evaluation.

AI may assist engineering, testing, and research organization. It is not the strategy brain and has no authority to promote a candidate or make trading decisions.

## License

MIT
