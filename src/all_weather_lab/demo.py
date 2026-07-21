"""Command-line entrypoint for the deterministic public demonstration."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from .backtest import run_backtest
from .config import ResearchConfig
from .data import generate_synthetic_returns


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=Path("artifacts"))
    args = parser.parse_args()

    config = ResearchConfig()
    returns = generate_synthetic_returns()
    result = run_backtest(returns, config)

    args.output.mkdir(parents=True, exist_ok=True)
    result.weights.round(8).to_csv(args.output / "demo_weights.csv")
    result.daily.round(8).to_csv(args.output / "demo_daily.csv")
    (args.output / "demo_summary.json").write_text(
        json.dumps(result.summary, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )

    print(json.dumps(result.summary, ensure_ascii=False, indent=2))
    print(f"wrote deterministic artifacts to {args.output}")


if __name__ == "__main__":
    main()
