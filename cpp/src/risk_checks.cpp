#include "risk_checks.hpp"

#include <cmath>

namespace arb {

bool RiskChecks::approve(const OrderIntent& order, std::int32_t current_position) const noexcept {
    if (order.qty == 0 || order.qty > limits_.max_order_qty) {
        return false;
    }
    const auto projected_position =
        current_position + (order.is_buy ? static_cast<std::int32_t>(order.qty) : -static_cast<std::int32_t>(order.qty));
    if (std::abs(projected_position) > limits_.max_gross_position) {
        return false;
    }
    const double notional = order.px * static_cast<double>(order.qty);
    return notional <= limits_.max_notional_per_order;
}

}  // namespace arb
