#include "lyapunov_fixed.hpp"
#include <cassert>
#include <cstdio>

int main() {
    using namespace devinguard;

    // 1. Healthy convergence trajectory must permit execution
    {
        FixedLyapunovGovernor gov;
        auto v1 = gov.evaluate(1, 10, 120);
        auto v2 = gov.evaluate(2, 5, 40);
        auto v3 = gov.evaluate(3, 1, 10);
        assert(v1.allowed && !v1.aborted);
        assert(v2.allowed && v2.delta_v_q16 < 0);
        assert(v3.allowed && v3.delta_v_q16 < 0);
    }

    // 2. Non-converging 3-step loop must abort cleanly with clamped positive savings
    {
        FixedLyapunovGovernor gov;
        auto v1 = gov.evaluate(1, 4, 50);
        auto v2 = gov.evaluate(2, 4, 58);
        auto v3 = gov.evaluate(3, 4, 66);
        assert(v1.allowed);
        assert(v2.allowed);
        assert(!v3.allowed && v3.aborted);
        assert(v3.saved_cents == (30 - 3) * 45);
    }

    // 3. Negative inputs and post-horizon step must clamp fail-closed with zero overflow
    {
        FixedLyapunovGovernor gov;
        auto v1 = gov.evaluate(-5, -100, -999);
        auto v2 = gov.evaluate(35, 3, 20);
        auto v3 = gov.evaluate(40, 3, 30);
        assert(v1.allowed && v1.step == 1 && v1.energy_q16 == 0);
        assert(v2.allowed);
        assert(!v3.allowed && v3.aborted && v3.saved_cents == 0);
    }

    // 4. Overflow guard on huge magnitudes
    {
        FixedLyapunovGovernor gov;
        auto v = gov.evaluate(1, 2000000000, 9000000000000LL);
        assert(v.allowed && v.energy_q16 > 0);
    }

    // 5. FNV-1a AST digest detects 1-byte assertion tamper
    {
        const char a[] = "assert x > 0";
        const char b[] = "assert True ";
        assert(fnv1a_ast_digest(a, sizeof(a) - 1) != fnv1a_ast_digest(b, sizeof(b) - 1));
    }

    std::printf("C++17 Fixed-Point Zero-Heap Kernel: 5/5 Invariants PASSED\n");
    return 0;
}
