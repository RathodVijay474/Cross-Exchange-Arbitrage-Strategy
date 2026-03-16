from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

import pandas as pd


@dataclass(frozen=True)
class QuoteEvent:
    ts: pd.Timestamp
    symbol: str
    venue: str
    bid_px: float
    ask_px: float
    bid_sz: int
    ask_sz: int


def load_quotes(path: str | Path) -> pd.DataFrame:
    frame = pd.read_csv(path, parse_dates=["ts"])
    required = {"ts", "symbol", "venue", "bid_px", "ask_px", "bid_sz", "ask_sz"}
    missing = required.difference(frame.columns)
    if missing:
        raise ValueError(f"Missing columns: {sorted(missing)}")
    frame = frame.sort_values(["ts", "venue"], kind="mergesort").reset_index(drop=True)
    return frame


def normalize_quotes(frame: pd.DataFrame) -> pd.DataFrame:
    normalized = frame.copy()
    normalized["mid_px"] = (normalized["bid_px"] + normalized["ask_px"]) / 2.0
    normalized["spread"] = normalized["ask_px"] - normalized["bid_px"]
    normalized["microprice"] = (
        normalized["ask_px"] * normalized["bid_sz"] + normalized["bid_px"] * normalized["ask_sz"]
    ) / (normalized["bid_sz"] + normalized["ask_sz"])
    return normalized


def as_events(frame: pd.DataFrame) -> list[QuoteEvent]:
    return [
        QuoteEvent(
            ts=row.ts,
            symbol=row.symbol,
            venue=row.venue,
            bid_px=float(row.bid_px),
            ask_px=float(row.ask_px),
            bid_sz=int(row.bid_sz),
            ask_sz=int(row.ask_sz),
        )
        for row in frame.itertuples(index=False)
    ]
