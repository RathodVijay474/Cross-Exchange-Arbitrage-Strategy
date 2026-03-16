#include <cstdlib>
#include <iostream>

#include "arbitrage_detector.hpp"
#include "risk_checks.hpp"

int main() {
    arb::ArbitrageDetector detector(5.0);
    arb::Quote buy {"XYZ", "EXCHANGE_A", 100.0, 100.01, 1000, 1000, 1};
    arb::Quote sell {"XYZ", "EXCHANGE_B", 100.08, 100.10, 900, 900, 2};
    auto opp = detector.detect(buy, sell);
    if (!opp || opp->qty != 900) {
        std::cerr << "detector failed\n";
        return EXIT_FAILURE;
    }

    arb::RiskChecks risk({500, 2000, 100000.0});
    arb::OrderIntent valid {"XYZ", "EXCHANGE_A", 100.01, 500, true};
    arb::OrderIntent invalid {"XYZ", "EXCHANGE_A", 1000.0, 500, true};

    if (!risk.approve(valid, 0)) {
        std::cerr << "expected valid order approval\n";
        return EXIT_FAILURE;
    }
    if (risk.approve(invalid, 0)) {
        std::cerr << "expected invalid order rejection\n";
        return EXIT_FAILURE;
    }

    std::cout << "arb_tests passed\n";
    return EXIT_SUCCESS;
}
