from __future__ import annotations

from dataclasses import asdict, dataclass

import numpy as np
import pandas as pd

from .config import StrategyConfig, load_config
from .data_pipeline import load_quotes, normalize_quotes
from .metrics import PerformanceMetrics, summarize_performance
from .signals import ArbitrageSignal, compute_pair_features, generate_signals


@dataclass(frozen=True)
class FillRecord:
    ts: str
    symbol: str
    buy_venue: str
    sell_venue: str
    qty: int
    gross_pnl: float
    net_pnl: float
    spread_bps: float


def _signal_to_fill(signal: ArbitrageSignal, cfg: StrategyConfig) -> FillRecord:
    slippage_multiplier = cfg.slippage_bps / 10_000.0
    effective_buy_px = signal.buy_px * (1.0 + slippage_multiplier)
    effective_sell_px = signal.sell_px * (1.0 - slippage_multiplier)
    gross_pnl = (effective_sell_px - effective_buy_px) * signal.qty
    fees = (
        cfg.per_share_fee[signal.buy_venue] * signal.qty
        + cfg.per_share_fee[signal.sell_venue] * signal.qty
        - cfg.rebate_per_share[signal.buy_venue] * signal.qty
        - cfg.rebate_per_share[signal.sell_venue] * signal.qty
    )
    net_pnl = gross_pnl - fees
    return FillRecord(
        ts=signal.ts.isoformat(),
        symbol=signal.symbol,
        buy_venue=signal.buy_venue,
        sell_venue=signal.sell_venue,
        qty=signal.qty,
        gross_pnl=float(gross_pnl),
        net_pnl=float(net_pnl),
        spread_bps=signal.spread_bps,
    )


def run_backtest(quotes_path: str, config_path: str) -> tuple[list[dict], PerformanceMetrics]:
    cfg: StrategyConfig = load_config(config_path)
    quotes = normalize_quotes(load_quotes(quotes_path))
    features = compute_pair_features(quotes, cfg)
    signals = generate_signals(features, cfg)
    fills = [_signal_to_fill(signal, cfg) for signal in signals]
    metrics = summarize_performance(pd.DataFrame(asdict(fill) for fill in fills), cfg)
    return [asdict(fill) for fill in fills], metrics
