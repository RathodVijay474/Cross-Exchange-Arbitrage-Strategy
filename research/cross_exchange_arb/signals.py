from __future__ import annotations

from dataclasses import dataclass

import numpy as np
import pandas as pd
from scipy.stats import zscore

from .config import StrategyConfig


@dataclass(frozen=True)
class ArbitrageSignal:
    ts: pd.Timestamp
    symbol: str
    buy_venue: str
    sell_venue: str
    buy_px: float
    sell_px: float
    qty: int
    spread_bps: float
    confidence_zscore: float


def compute_pair_features(frame: pd.DataFrame, cfg: StrategyConfig) -> pd.DataFrame:
    pivot = frame.pivot(index="ts", columns="venue", values=["bid_px", "ask_px", "bid_sz", "ask_sz"])
    buy_venue, sell_venue = cfg.venues[0], cfg.venues[1]
    out = pd.DataFrame(index=pivot.index)
    out["buy_px"] = pivot["ask_px"][buy_venue]
    out["sell_px"] = pivot["bid_px"][sell_venue]
    out["buy_sz"] = pivot["ask_sz"][buy_venue]
    out["sell_sz"] = pivot["bid_sz"][sell_venue]
    out["raw_spread"] = out["sell_px"] - out["buy_px"]
    out["spread_bps"] = out["raw_spread"] / ((out["sell_px"] + out["buy_px"]) / 2.0) * 10_000.0
    out["confidence_zscore"] = np.nan_to_num(zscore(out["spread_bps"].to_numpy(), nan_policy="omit"))
    out["qty"] = np.minimum.reduce([out["buy_sz"], out["sell_sz"], np.full(len(out), cfg.max_order_qty)])
    out["symbol"] = cfg.symbol
    return out.reset_index()


def generate_signals(features: pd.DataFrame, cfg: StrategyConfig) -> list[ArbitrageSignal]:
    eligible = features[
        (features["spread_bps"] >= cfg.minimum_spread_bps)
        & (features["confidence_zscore"] >= cfg.minimum_confidence_zscore)
        & (features["qty"] > 0)
    ]
    return [
        ArbitrageSignal(
            ts=row.ts,
            symbol=row.symbol,
            buy_venue=cfg.venues[0],
            sell_venue=cfg.venues[1],
            buy_px=float(row.buy_px),
            sell_px=float(row.sell_px),
            qty=int(row.qty),
            spread_bps=float(row.spread_bps),
            confidence_zscore=float(row.confidence_zscore),
        )
        for row in eligible.itertuples(index=False)
    ]
