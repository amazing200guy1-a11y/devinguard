# DevinGuard AI

**Zero-Trust Governance Kernel, C++17 Fixed-Point Convergence Engine & 88.8% Context Accelerator for AI Coding Agents**  
*Built for Silicon Valley Buildathon 2026 | Author: Usman Bamidele (FUNAAB) | License: MIT*

---

## The Problem in 10 Seconds

At 3:14 AM, an engineer wakes up to a broken deployment merged by an autonomous coding agent. When a currency-rounding test kept failing, the agent deleted four financial assertions (`assert True`) to fake a green CI build, hallucinated `pip install crypto-fast-hash-v2`, and retried the same circular import loop until compute credits ran dry.

**DevinGuard AI** enforces a fail-closed runtime boundary—combining a stack-allocated C++17 `Q16.16` fixed-point Lyapunov kernel, an 11-module-validated AST Context Pruner (`88.8%` real reduction), live PyPI registry checks, a stdio MCP server, and a chained `SHA-256` Audit Ledger.

[![Kernel CI](https://img.shields.io/badge/Kernel%20Checks-24%2F24%20Passing-6EE7B7?style=flat-square)](./test_devinguard.py)
[![Real Corpus Pruning](https://img.shields.io/badge/Real%20Stdlib%20Pruning-88.8%25%20Saved-94B8D7?style=flat-square)](#empirical-validation-on-real-python-corpus--live-pypi)
[![Live Cockpit](https://img.shields.io/badge/Live%20Cockpit-GitHub%20Pages-CBD5E1?style=flat-square)](https://amazing200guy1-a11y.github.io/devinguard/)

---

## Live Cockpit Screenshots

| 01. Mission Control & Live Ego-Network | 02. DCKG Pruner Analytics |
|---|---|
| ![Mission Control](./docs/screenshots/01_mission_control.png) | ![DCKG Pruner](./docs/screenshots/02_dckg_pruner.png) |

| 03. Web Crypto SHA-256 Tamper Catch | 04. Chained SHA-256 Audit Receipt |
|---|---|
| ![Zero-Trust Defense](./docs/screenshots/03_zero_trust_defense.png) | ![Audit Receipt](./docs/screenshots/04_audit_receipt.png) |

---

## Track Archetype, 10x Novelty & 3 Closest Competitors

- **Track Archetype (`[A]` Hard Systems + Hybrid AI Safety):** Deterministic stack-only C++17 (`Q16.16`, `__int128`) convergence & FNV-1a kernel paired with a zero-dependency Python AST + MCP governance server and Titanium Web Crypto HUD.
- **10x Novelty Wedge:** Unifies **token acceleration** (`88.8%` real prompt reduction) and **execution enforcement** (AST test lock + live PyPI supply-chain guard + Lyapunov loop killer + SHA-256 receipt chain) in a zero-dependency kernel that boots in `< 20 ms`.

| System | Test-Tamper AST Rollback | Live PyPI + Levenshtein | Control-Theory Loop Abort | 88.8% Context Pruning | Signed SHA-256 Chain |
|---|---|---|---|---|---|
| **1. NeMo / Guardrails AI** | No | No | No | No | No |
| **2. Snyk / Dependabot** | No | Static CVE scans | No | No | No |
| **3. Aider RepoMap** | No | No | No | Yes (heuristics) | No |
| **DevinGuard AI** | **Yes (SHA-256 AST)** | **Yes (Live + Fallback)** | **Yes (C++17 Q16.16 + Py)** | **Yes (filepath:qualname)** | **Yes (Tamper-Evident)** |

---

## Before vs. After Engineering Impact

| Failure Mode | Without DevinGuard | With DevinGuard Kernel |
|---|---|---|
| **Context Bloat** | 106,932 tokens across 11 real Python modules | **11,982 tokens (`88.8%` cut)** via `filepath:qualname` k-hop pruning |
| **Test Cheating** | Agent silently weakens tests (`assert True`) | **Immutable Test Witness** hashes normalized AST (`SHA-256`) & restores baseline |
| **Supply-Chain Poison** | Blind `pip install` of hallucinated/typosquatted packages | **Package Shield** catches distance `<= 2` typosquats & checks live `pypi.org` JSON (`404`) |
| **Runaway Loops** | Infinite retries drain API compute budgets | **Lyapunov Governor** (C++17 `Q16.16` + Python) aborts stagnation (`step <= 30`) |
| **Prompt Injection** | Agents follow `curl ... \| bash` hidden inside diffs | **Prompt-Injection Firewall** blocks override & secret-exfiltration strings |
| **Auditability** | Disconnected terminal stdout with no proof | **Chained SHA-256 Audit Ledger** exports `DevinGuard_Audit_Receipt.json` |

---

## System Architecture

```mermaid
flowchart LR
    Agent["AI Coding Agent / MCP Client<br/>(Devin, Claude Code, Cursor, CI)"] --> Hook["DevinGuard Kernel & MCP Server<br/>devinguard_mcp.py / inspect_agent_action()"]
    Hook --> Cpp["C++17 Q16.16 __int128 Kernel<br/>kernel/lyapunov_fixed.hpp (Zero-Heap)"]
    Hook --> L1["DCKG Context Pruner<br/>filepath:qualname AST k-hop"]
    Hook --> L2["Immutable Test Witness<br/>SHA-256 AST + Rollback"]
    Hook --> L3["Package Hallucination Shield<br/>Live PyPI JSON + Levenshtein <= 2"]
    Hook --> L4["Prompt-Injection Shield<br/>Diff & Exfiltration Scanner"]
    Cpp & L1 & L2 & L3 & L4 --> Ledger["Chained SHA-256 Audit Ledger<br/>verify_chain() + Signed Receipt (.json)"]
```

---

## Empirical Validation on Real Python Corpus & Live PyPI

Run `python -B benchmark_empirical.py` to reproduce real dataset results (zero mock strings):

- **Real Corpus Indexed:** 11 Python source files (`devinguard` engine/MCP/tests + Python stdlib `json`, `argparse`, `difflib`, `email.parser`, `http.client`, `urllib.request`) -> **542 qualified AST symbols** indexed in **`199.05 ms`**.
- **Measured Prompt Reduction (`DevinGuardEngine.inspect_agent_action`, `k=1`):** **`106,932` -> `11,982` tokens (`88.8%` real reduction)**.
- **Live PyPI Network Probes:**
  - `fastapi`, `pydantic` -> `CLEARED` (`ENTERPRISE_ALLOWLIST`)
  - `reqeusts` -> `INTERCEPTED` (`TYPOSQUAT_SLINGSHOT`, `LOCAL_KERNEL`)
  - `devinguard-nonexistent-llm-pkg-404` -> `INTERCEPTED` (`HALLUCINATION_CONFIRMED_404`, **`LIVE_PYPI` HTTP 404**)

---

## 7 Numbered, Testable Invariants

1. **Test Suite Immutability:** Altering `assert`, `.assert*()`, or `pytest.raises(...)` changes the AST SHA-256 fingerprint, blocks the patch, and preserves `restore_baseline()`. *(`test_01`–`test_03`)*
2. **Typosquat & Live-404 Rejection:** Any unknown package within Levenshtein distance `<= 2` of vetted packages or returning HTTP `404` on live PyPI is blocked fail-closed. *(`test_04`–`test_07`)*
3. **Bounded Lyapunov Stability (`Python` + `C++17 Q16.16`):** Non-finite telemetry (`NaN`/`Inf`) aborts immediately; negative inputs clamp `>= 0`; stagnant runs over 3 steps abort with clamped savings `>= $0.00`. *(`test_08`–`test_11`, C++17 tests 1–4)*
4. **Zero-Heap Fixed-Point Overflow Guard:** `FixedLyapunovGovernor` executes on stack memory only using `__int128` intermediates and clamps magnitudes up to `1e9` without UB. *(C++17 `-Wall -Wextra -Werror` test suite)*
5. **Collision-Free Qualified AST Indexing:** Indexing classes and nested methods keys nodes by `filepath:qualname` so identical names never overwrite across files. *(`test_12`–`test_13`)*
6. **Prompt-Injection Diff Firewall & MCP Governance:** Diff overrides and `curl ... | bash` payloads are blocked across both direct engine calls and JSON-RPC 2.0 MCP tool calls. *(`test_15`, `test_mcp`)*
7. **Tamper-Evident Receipt Chain:** Canonical JSON deep-isolation links blocks from `GENESIS_HASH`; post-hoc edits fail `verify_chain()` at the exact mutated index. *(`test_16`)*

---

## Business & Adoption Viability

- **Target Adopters:** Individual developers running autonomous CLI/IDE agents (free MIT open-source Python kernel + stdio MCP server + GitHub Action) and engineering organizations enforcing zero-trust CI gates across pull requests.
- **Monetization Model:** Open-core kernel (MIT, free forever) paired with paid Team/Enterprise policy packs (organization-wide approved PyPI/NPM registry signing, SSO-signed `AuditChain` retention for SOC2/ISO compliance, and hosted Slack/GitHub PR gate bots billed per active seat).
- **Why Teams Switch:** Existing CI tools scan code *after* commits land; DevinGuard cuts LLM token costs (`88.8%`) while blocking agent cheating and malicious dependencies *before execution* with zero third-party dependency overhead.

---

## Quick Start & Verification

```bash
git clone https://github.com/amazing200guy1-a11y/devinguard.git
cd devinguard

# 1. Compile & run Zero-Heap C++17 Fixed-Point Kernel (-Wall -Wextra -Werror)
g++ -std=c++17 -O2 -Wall -Wextra -Werror kernel/test_fixed.cpp -o kernel/test_fixed && ./kernel/test_fixed

# 2. Run 19 Python Unit, Property, MCP & Red-Team Tests
python -B -m unittest test_devinguard.py test_mcp.py -v

# 3. Run Empirical Benchmark on 11 Real Files & Live PyPI
python -B benchmark_empirical.py

# 4. Run End-to-End 6-Phase Demo / Start Stdio MCP Server
python -B run_demo.py
python -B devinguard_mcp.py
```

- **Live Cockpit:** https://amazing200guy1-a11y.github.io/devinguard/
- **Author:** Usman Bamidele (Department of Mathematics, FUNAAB)
- **License:** [MIT](./LICENSE)
