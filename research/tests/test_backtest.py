from pathlib import Path

from cross_exchange_arb.backtest import run_backtest


ROOT = Path(__file__).resolve().parents[2]


def test_sample_backtest_produces_positive_pnl() -> None:
    fills, metrics = run_backtest(
        str(ROOT / "data" / "sample" / "equities_quotes.csv"),
        str(ROOT / "config" / "strategy.yaml"),
    )
    assert fills
    assert metrics.trades == len(fills)
    assert metrics.net_pnl > 0
    assert metrics.avg_spread_bps >= 5.0
