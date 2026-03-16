from __future__ import annotations

from dataclasses import asdict, dataclass

import numpy as np
import pandas as pd

from .config import StrategyConfig


@dataclass(frozen=True)
class PerformanceMetrics:
    trades: int
    gross_pnl: float
    net_pnl: float
    avg_trade_pnl: float
    win_rate: float
    sharpe_like: float
    max_drawdown: float
    avg_spread_bps: float
    latency_budget_micros: int

    def to_dict(self) -> dict:
        return asdict(self)


def summarize_performance(fills: pd.DataFrame, cfg: StrategyConfig) -> PerformanceMetrics:
    if fills.empty:
        return PerformanceMetrics(0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, cfg.latency_budget_micros)

    pnl = fills["net_pnl"].to_numpy(dtype=float)
    cumulative = np.cumsum(pnl)
    peaks = np.maximum.accumulate(cumulative)
    drawdown = cumulative - peaks
    sharpe_like = float(np.mean(pnl) / np.std(pnl)) if len(pnl) > 1 and np.std(pnl) > 0 else 0.0
    return PerformanceMetrics(
        trades=int(len(fills)),
        gross_pnl=float(fills["gross_pnl"].sum()),
        net_pnl=float(fills["net_pnl"].sum()),
        avg_trade_pnl=float(fills["net_pnl"].mean()),
        win_rate=float((fills["net_pnl"] > 0).mean()),
        sharpe_like=sharpe_like,
        max_drawdown=float(drawdown.min()),
        avg_spread_bps=float(fills["spread_bps"].mean()),
        latency_budget_micros=cfg.latency_budget_micros,
    )
