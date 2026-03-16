#include "arbitrage_detector.hpp"

#include <algorithm>

namespace arb {

std::optional<Opportunity> ArbitrageDetector::detect(const Quote& buy_side, const Quote& sell_side) const noexcept {
    const double mid = (buy_side.ask_px + sell_side.bid_px) / 2.0;
    if (mid <= 0.0) {
        return std::nullopt;
    }
    const double raw_spread = sell_side.bid_px - buy_side.ask_px;
    const double spread_bps = raw_spread / mid * 10000.0;
    if (spread_bps < minimum_spread_bps_) {
        return std::nullopt;
    }

    Opportunity opp;
    opp.symbol = buy_side.symbol;
    opp.buy_venue = buy_side.venue;
    opp.sell_venue = sell_side.venue;
    opp.buy_px = buy_side.ask_px;
    opp.sell_px = sell_side.bid_px;
    opp.qty = std::min(buy_side.ask_sz, sell_side.bid_sz);
    opp.spread_bps = spread_bps;
    return opp;
}

}  // namespace arb
