#pragma once

#include <cstdint>

namespace devinguard {

/**
 * Stack-allocated, zero-heap Q16.16 fixed-point Lyapunov Convergence Governor.
 * Avoids floating-point drift, NaN traps, and dynamic heap allocation.
 * Uses 128-bit intermediate multiplication (__int128) to guarantee overflow safety.
 */
class FixedLyapunovGovernor {
public:
    static constexpr int64_t ONE_Q16 = 65536LL;            // 1.0 in Q16.16
    static constexpr int64_t ALPHA_ERR_Q16 = 10LL * ONE_Q16;
    static constexpr int64_t BETA_EDIT_Q16 = 2LL * ONE_Q16;
    static constexpr int64_t TOLERANCE_Q16 = 6554LL;       // ~0.10 in Q16.16
    static constexpr int32_t MAX_HORIZON_STEPS = 30;
    static constexpr int64_t COST_PER_STEP_CENTS = 45;     // $0.45 per step

    struct Verdict {
        bool allowed;
        bool aborted;
        int32_t step;
        int64_t energy_q16;
        int64_t delta_v_q16;
        int64_t saved_cents;
    };

    FixedLyapunovGovernor() noexcept
        : count_(0), stagnant_run_(0), prev_energy_q16_(0) {}

    // Integer floor log2(x + 1) approximation in Q16.16 with linear fractional interpolation
    static int64_t log2p1_q16(uint64_t val) noexcept {
        uint64_t v = val + 1ULL;
        int32_t msb = 0;
        uint64_t tmp = v;
        while (tmp > 1ULL) {
            tmp >>= 1U;
            ++msb;
        }
        uint64_t base = 1ULL << msb;
        uint64_t rem = v - base;
        __int128 frac = (static_cast<__int128>(rem) << 16) / static_cast<__int128>(base);
        return (static_cast<int64_t>(msb) << 16) + static_cast<int64_t>(frac);
    }

    Verdict evaluate(int32_t raw_step, int32_t raw_errors, int64_t raw_edit_dist) noexcept {
        int32_t step = raw_step < 1 ? 1 : raw_step;
        uint64_t errs = raw_errors < 0 ? 0ULL : static_cast<uint64_t>(raw_errors);
        uint64_t edits = raw_edit_dist < 0 ? 0ULL : static_cast<uint64_t>(raw_edit_dist);

        // Bounds guard against integer overflow on absurd error magnitudes
        if (errs > 1000000ULL) errs = 1000000ULL;
        if (edits > 1000000000ULL) edits = 1000000000ULL;

        __int128 v_err = static_cast<__int128>(errs) * ALPHA_ERR_Q16;
        __int128 v_edit = (static_cast<__int128>(BETA_EDIT_Q16) * log2p1_q16(edits)) >> 16;
        int64_t energy = static_cast<int64_t>(v_err + v_edit);

        if (count_ == 0) {
            prev_energy_q16_ = energy;
            count_ = 1;
            stagnant_run_ = 1;
            return {true, false, step, energy, 0, 0};
        }

        int64_t delta_v = energy - prev_energy_q16_;
        prev_energy_q16_ = energy;
        ++count_;

        if (delta_v >= -TOLERANCE_Q16) {
            ++stagnant_run_;
        } else {
            stagnant_run_ = 1;
        }

        if (stagnant_run_ >= 3) {
            int32_t remaining = MAX_HORIZON_STEPS > step ? (MAX_HORIZON_STEPS - step) : 0;
            int64_t saved = static_cast<int64_t>(remaining) * COST_PER_STEP_CENTS;
            return {false, true, step, energy, delta_v, saved};
        }

        return {true, false, step, energy, delta_v, 0};
    }

private:
    int32_t count_;
    int32_t stagnant_run_;
    int64_t prev_energy_q16_;
};

/**
 * Stack-only 64-bit FNV-1a streaming hash for normalized AST byte guards.
 */
inline uint64_t fnv1a_ast_digest(const char* data, uint64_t len) noexcept {
    constexpr uint64_t OFFSET = 14695981039346656037ULL;
    constexpr uint64_t PRIME  = 1099511628211ULL;
    uint64_t h = OFFSET;
    if (!data) return h;
    for (uint64_t i = 0; i < len; ++i) {
        h ^= static_cast<uint8_t>(data[i]);
        h *= PRIME;
    }
    return h;
}

} // namespace devinguard
