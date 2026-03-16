# Performance Metrics

## Research Metrics

The sample dataset is deterministic and intended only to verify pipeline correctness. The generated metrics file is written to `docs/sample_backtest_metrics.json` by the Python CLI.

Current sample output from `2026-03-16`:

- `trades`: `3`
- `gross_pnl`: `84.9910`
- `net_pnl`: `77.7910`
- `avg_trade_pnl`: `25.9303`
- `win_rate`: `1.0`
- `sharpe_like`: `10.9980`
- `max_drawdown`: `0.0`
- `avg_spread_bps`: `6.6627`

Tracked metrics:

- `trades`: number of arbitrage fills
- `gross_pnl`: pre-fee profit
- `net_pnl`: post-fee profit
- `avg_trade_pnl`: mean PnL per fill
- `win_rate`: profitable fill ratio
- `sharpe_like`: mean divided by standard deviation of fill PnL
- `max_drawdown`: running PnL drawdown
- `avg_spread_bps`: average captured spread

## Execution Metrics

The C++ benchmark reports:

- total detector iterations
- number of arbitrage hits
- total runtime in nanoseconds
- average nanoseconds per detection call

Current local benchmark output from `2026-03-16` in [cpp_benchmark.txt](E:\Rathod\Programming\AlgoTrading_Strategies\Cross Exchange Arbitrage Strategy\docs\cpp_benchmark.txt):

- `iterations`: `1,000,000`
- `hits`: `1,000,000`
- `total_ns`: `586,730,600`
- `avg_ns_per_detect`: `586.731`

Current local C++ test output is stored in [cpp_test_output.txt](E:\Rathod\Programming\AlgoTrading_Strategies\Cross Exchange Arbitrage Strategy\docs\cpp_test_output.txt).

## Latency Targets

Configured target:

- detection and pre-trade checks under `900` microseconds end-to-end per opportunity

Recommended production measurement:

1. Hardware timestamp market-data ingress.
2. Measure detector, risk, and order-serialization stages separately.
3. Report p50, p95, p99, and max latency, not only averages.
4. Count dropped quotes, queue occupancy, and rejection reasons.
