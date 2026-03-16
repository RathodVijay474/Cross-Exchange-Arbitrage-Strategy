from __future__ import annotations

import argparse
import json
from pathlib import Path

from .backtest import run_backtest


def main() -> None:
    parser = argparse.ArgumentParser(description="Cross-exchange arbitrage research CLI")
    subparsers = parser.add_subparsers(dest="command", required=True)

    backtest_parser = subparsers.add_parser("run-backtest", help="Run sample backtest")
    backtest_parser.add_argument("--data", required=True)
    backtest_parser.add_argument("--config", required=True)
    backtest_parser.add_argument("--output", required=True)

    args = parser.parse_args()

    if args.command == "run-backtest":
        fills, metrics = run_backtest(args.data, args.config)
        payload = {"fills": fills, "metrics": metrics.to_dict()}
        output = Path(args.output)
        output.write_text(json.dumps(payload, indent=2), encoding="utf-8")
        print(json.dumps(payload["metrics"], indent=2))


if __name__ == "__main__":
    main()
