#include <chrono>
#include <cstdint>
#include <iostream>

#include "arbitrage_detector.hpp"

int main() {
    arb::ArbitrageDetector detector(5.0);
    arb::Quote buy {"XYZ", "EXCHANGE_A", 100.0, 100.01, 1000, 1000, 1};
    arb::Quote sell {"XYZ", "EXCHANGE_B", 100.08, 100.10, 900, 900, 2};

    constexpr std::uint64_t iterations = 1'000'000;
    const auto start = std::chrono::steady_clock::now();
    std::uint64_t hits = 0;
    for (std::uint64_t i = 0; i < iterations; ++i) {
        auto opp = detector.detect(buy, sell);
        if (opp) {
            ++hits;
        }
    }
    const auto end = std::chrono::steady_clock::now();
    const auto nanos = std::chrono::duration_cast<std::chrono::nanoseconds>(end - start).count();
    const double avg_nanos = static_cast<double>(nanos) / static_cast<double>(iterations);

    std::cout << "iterations=" << iterations << '\n';
    std::cout << "hits=" << hits << '\n';
    std::cout << "total_ns=" << nanos << '\n';
    std::cout << "avg_ns_per_detect=" << avg_nanos << '\n';
    return 0;
}
