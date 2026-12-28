#include "lyapunov_fixed.hpp"
#include <cstdio>
#include <cstdlib>

int main(int argc, char** argv) {
    if (argc < 4) {
        std::printf("{\"error\":\"usage: devinguard_kernel_cpp <step> <errors> <edit_dist>\"}\n");
        return 1;
    }
    int32_t step = static_cast<int32_t>(std::atoi(argv[1]));
    int32_t errs = static_cast<int32_t>(std::atoi(argv[2]));
    int64_t edit = static_cast<int64_t>(std::atoll(argv[3]));

    devinguard::FixedLyapunovGovernor gov;
    auto v = gov.evaluate(step, errs, edit);
    std::printf(
        "{\"allowed\":%s,\"aborted\":%s,\"step\":%d,\"energy_q16\":%lld,\"delta_v_q16\":%lld,\"saved_cents\":%lld}\n",
        v.allowed ? "true" : "false",
        v.aborted ? "true" : "false",
        v.step,
        static_cast<long long>(v.energy_q16),
        static_cast<long long>(v.delta_v_q16),
        static_cast<long long>(v.saved_cents)
    );
    return 0;
}
