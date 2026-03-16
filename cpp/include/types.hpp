#pragma once

#include <cstdint>
#include <string>

namespace arb {

struct Quote {
    std::string symbol;
    std::string venue;
    double bid_px {};
    double ask_px {};
    std::uint32_t bid_sz {};
    std::uint32_t ask_sz {};
    std::uint64_t ts_nanos {};
};

struct Opportunity {
    std::string symbol;
    std::string buy_venue;
    std::string sell_venue;
    double buy_px {};
    double sell_px {};
    std::uint32_t qty {};
    double spread_bps {};
};

struct RiskLimits {
    std::uint32_t max_order_qty {500};
    std::int32_t max_gross_position {2000};
    double max_notional_per_order {100000.0};
};

struct OrderIntent {
    std::string symbol;
    std::string venue;
    double px {};
    std::uint32_t qty {};
    bool is_buy {};
};

}  // namespace arb
