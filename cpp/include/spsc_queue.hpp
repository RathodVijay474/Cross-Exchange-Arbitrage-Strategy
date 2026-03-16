#pragma once

#include <array>
#include <atomic>
#include <cstddef>
#include <optional>

namespace arb {

template <typename T, std::size_t Capacity>
class SpscQueue {
  public:
    bool push(const T& value) noexcept {
        const auto head = head_.load(std::memory_order_relaxed);
        const auto next = increment(head);
        if (next == tail_.load(std::memory_order_acquire)) {
            return false;
        }
        buffer_[head] = value;
        head_.store(next, std::memory_order_release);
        return true;
    }

    std::optional<T> pop() noexcept {
        const auto tail = tail_.load(std::memory_order_relaxed);
        if (tail == head_.load(std::memory_order_acquire)) {
            return std::nullopt;
        }
        auto value = buffer_[tail];
        tail_.store(increment(tail), std::memory_order_release);
        return value;
    }

  private:
    static constexpr std::size_t increment(std::size_t value) noexcept {
        return (value + 1U) % Capacity;
    }

    std::array<T, Capacity> buffer_ {};
    std::atomic<std::size_t> head_ {0};
    std::atomic<std::size_t> tail_ {0};
};

}  // namespace arb
