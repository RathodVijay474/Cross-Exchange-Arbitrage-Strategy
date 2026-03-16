#pragma once

#include <optional>

#include "types.hpp"

namespace arb {

class ArbitrageDetector {
  public:
    explicit ArbitrageDetector(double minimum_spread_bps) : minimum_spread_bps_(minimum_spread_bps) {}

    std::optional<Opportunity> detect(const Quote& buy_side, const Quote& sell_side) const noexcept;

  private:
    double minimum_spread_bps_;
};

}  // namespace arb
