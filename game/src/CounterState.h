#pragma once
#include <cstdint>
#include <limits>

class CounterState {
public:
    void Reset() { value_ = 0; }
    void Increment() {
        if (value_ != std::numeric_limits<std::uint32_t>::max()) ++value_;
    }
    std::uint32_t Value() const { return value_; }
private:
    std::uint32_t value_ = 0;
};
