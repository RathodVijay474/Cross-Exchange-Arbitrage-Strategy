# Cross Exchange Arbitrage Strategy

Research-to-execution scaffold for real-time cross-exchange arbitrage in listed equities. The project separates:

- `research/`: Python market-data pipeline, signal generation, backtesting, and metrics.
- `cpp/`: C++20 low-latency execution gateway scaffold with normalization, detection, risk checks, and queueing.
- `config/`: Strategy and venue configuration.
- `data/sample/`: Deterministic sample market data for validation.
- `docs/`: Architecture, operations, and performance notes.

## Strategy Scope

The source brief describes crypto arbitrage, but this implementation is adapted for real-time stock markets. In production, equities arbitrage requires:

- access to exchange or venue-specific market data,
- routing to brokers/venues allowed for the instrument universe,
- explicit treatment of fees, rebates, borrow constraints, and regulatory controls.

This repository provides a production-oriented starting point rather than a deployable trading system. Real exchange connectivity, certification, and compliance controls must be completed before live use.

## Quick Start

### Python research

```bash
cd research
python -m venv .venv
.venv\Scripts\activate
pip install -e .[dev]
python -m cross_exchange_arb.cli run-backtest --data ..\data\sample\equities_quotes.csv --config ..\config\strategy.yaml --output ..\docs\sample_backtest_metrics.json
pytest
```

### C++ execution

```bash
cmake -S cpp -B cpp\build -DCMAKE_BUILD_TYPE=Release
cmake --build cpp\build --config Release
ctest --test-dir cpp\build --output-on-failure -C Release
.\cpp\build\Release\arb_gateway.exe
.\cpp\build\Release\arb_benchmark.exe
```

## Deliverables

- Python research sandbox with bit-stable event processing.
- C++20 execution gateway scaffold with lock-free SPSC queue.
- Risk check layer before order release.
- Sample documentation, tests, and benchmark methodology.

See [Architecture](E:\Rathod\Programming\AlgoTrading_Strategies\Cross Exchange Arbitrage Strategy\docs\architecture.md), [Data Pipeline](E:\Rathod\Programming\AlgoTrading_Strategies\Cross Exchange Arbitrage Strategy\docs\data_pipeline.md), [Operations](E:\Rathod\Programming\AlgoTrading_Strategies\Cross Exchange Arbitrage Strategy\docs\operations.md), and [Performance](E:\Rathod\Programming\AlgoTrading_Strategies\Cross Exchange Arbitrage Strategy\docs\performance.md).
