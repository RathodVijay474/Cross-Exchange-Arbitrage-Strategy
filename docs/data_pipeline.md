# Data Pipeline

## Source Model

The sample research pipeline assumes venue-level best bid/offer snapshots:

- `ts`: event timestamp
- `symbol`: traded equity
- `venue`: execution or quote venue identifier
- `bid_px`, `ask_px`: top-of-book prices
- `bid_sz`, `ask_sz`: displayed size

## Transform Stages

1. `load_quotes`
   Reads CSV input and enforces deterministic sort order.
2. `normalize_quotes`
   Adds `mid_px`, top-of-book spread, and `microprice`.
3. `compute_pair_features`
   Aligns the configured buy and sell venues by timestamp and computes spread basis points plus executable size.
4. `generate_signals`
   Emits only opportunities clearing spread and confidence filters.
5. `run_backtest`
   Converts signals to fills with fees, rebates, and slippage applied.
6. `summarize_performance`
   Aggregates fill-level metrics for review and parameter export.

## Real-Time Extension

For live equities deployment, replace the CSV input with:

- normalized multicast or broker market-data handlers,
- symbol mapping and corporate-action adjustment services,
- bounded queues into the execution process,
- persistent raw-feed capture for replay.

## Output Contracts

- Research output: JSON metrics and fill history
- Shared strategy contract: `config/strategy.yaml`
- Execution input: normalized `Quote` objects
