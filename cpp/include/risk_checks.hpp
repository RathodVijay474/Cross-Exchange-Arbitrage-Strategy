#pragma once

#include "types.hpp"

namespace arb {

class RiskChecks {
  public:
    explicit RiskChecks(RiskLimits limits) : limits_(limits) {}

    bool approve(const OrderIntent& order, std::int32_t current_position) const noexcept;

  private:
    RiskLimits limits_;
};

}  // namespace arb
