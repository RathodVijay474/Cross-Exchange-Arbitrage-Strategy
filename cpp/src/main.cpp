#include <chrono>
#include <iostream>

#include "arbitrage_detector.hpp"
#include "risk_checks.hpp"
#include "spsc_queue.hpp"

int main() {
    arb::SpscQueue<arb::Quote, 1024> queue;
    arb::ArbitrageDetector detector(5.0);
    arb::RiskChecks risk({500, 2000, 100000.0});

    arb::Quote a {"XYZ", "EXCHANGE_A", 100.00, 100.01, 1000, 900, 1};
    arb::Quote b {"XYZ", "EXCHANGE_B", 100.08, 100.10, 800, 850, 2};
    queue.push(a);
    queue.push(b);

    auto first = queue.pop();
    auto second = queue.pop();
    if (!first || !second) {
        return 1;
    }

    auto opp = detector.detect(*first, *second);
    if (!opp) {
        std::cout << "No opportunity\n";
        return 0;
    }

    arb::OrderIntent buy {opp->symbol, opp->buy_venue, opp->buy_px, opp->qty, true};
    arb::OrderIntent sell {opp->symbol, opp->sell_venue, opp->sell_px, opp->qty, false};

    const bool approved = risk.approve(buy, 0) && risk.approve(sell, 0);
    std::cout << "Opportunity spread_bps=" << opp->spread_bps << " qty=" << opp->qty
              << " risk_approved=" << std::boolalpha << approved << '\n';
    return 0;
}
