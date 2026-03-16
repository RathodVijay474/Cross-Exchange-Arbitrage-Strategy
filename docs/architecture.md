# Architecture

## Overview

The implementation follows a hybrid `Research -> Parameter Export -> Execution` path:

1. Python research layer ingests venue quotes, normalizes timestamps and microstructure fields, computes spreads, and backtests arbitrage decisions.
2. Strategy thresholds in `config/strategy.yaml` define the shared behavior boundary.
3. C++ execution layer consumes normalized quotes, detects opportunities, applies pre-trade risk checks, and stages orders through a lock-free queue.

## Data Pipeline

### Research pipeline

- Input: venue quote snapshots with `ts`, `symbol`, `venue`, `bid_px`, `ask_px`, `bid_sz`, `ask_sz`
- Normalize: sort deterministically, compute `mid_px`, `spread`, `microprice`
- Pairing: pivot venue data by timestamp for direct cross-venue comparison
- Signal generation: filter on spread threshold, z-score confidence, and executable quantity
- Backtesting: simulate slippage, fees, rebates, and produce fill-level PnL
- Metrics: aggregate trade count, PnL, win rate, drawdown, and latency budget conformance target

### Execution pipeline

- Market data adapters produce `Quote` objects
- `ArbitrageDetector` compares venue A ask versus venue B bid
- `RiskChecks` validates quantity, projected position, and notional limits
- Approved orders are ready for venue connectors or an OMS handoff

## Production Gaps To Close

- Real exchange or broker connectivity for equities
- Venue-specific clock synchronization and sequence handling
- Short-sale / locate / borrow controls
- Reg NMS, broker routing, and compliance logging
- Recovery, persistence, replay, and kill-switch infrastructure
