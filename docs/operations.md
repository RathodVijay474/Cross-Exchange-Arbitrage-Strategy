# Operations Guide

## Development Workflow

1. Calibrate fees, slippage, and thresholds in `config/strategy.yaml`.
2. Run the Python backtest against recorded quote data.
3. Export validated thresholds to the execution environment.
4. Build and run the C++ gateway tests and benchmarks.

## Deployment Notes

- Use synchronized clocks with PTP or equivalent.
- Keep venue inventory balanced to avoid transfer-dependent execution.
- Enforce session-level kill switches and stale-market-data checks.
- Separate paper trading, simulation, and live routing environments.

## Real-Time Equity Considerations

The provided source description is crypto-focused. For listed stocks, deployment normally routes through brokers, ATSs, or venue gateways rather than retail exchange APIs. Replace the placeholder venue names with your broker or venue topology and add:

- market session calendars,
- auction / halt logic,
- odd-lot and round-lot handling,
- short sale restrictions,
- routing fee/rebate schedules.
