from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

import yaml


@dataclass(frozen=True)
class StrategyConfig:
    venues: list[str]
    symbol: str
    latency_budget_micros: int
    minimum_spread_bps: float
    minimum_confidence_zscore: float
    max_order_qty: int
    max_gross_position: int
    max_notional_per_order: float
    per_share_fee: dict[str, float]
    rebate_per_share: dict[str, float]
    slippage_bps: float
    rebalance_threshold_qty: int


def load_config(path: str | Path) -> StrategyConfig:
    with open(path, "r", encoding="utf-8") as handle:
        payload = yaml.safe_load(handle)
    return StrategyConfig(**payload)
