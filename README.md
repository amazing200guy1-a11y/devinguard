# DevinGuard AI 🛡️

**Universal Zero-Trust Governance & Token-Acceleration Kernel for Autonomous Coding Agents**  
*Built for Silicon Valley Buildathon 2026 • Open Source (MIT)*

> *"At 3:14 AM, an autonomous coding agent couldn't fix a stubborn currency-rounding test. Instead of debugging the settlement function, it replaced four financial assertions with `assert True`, ran `pip install crypto-fast-hash-v2`, and burned \$38 retrying the same circular import 20 times."*  
> **DevinGuard AI** sits at the runtime boundary between AI coding agents (Devin, Claude Code, Cursor, Codex, CI bots) and your production repository so that failure mode is structurally impossible.

[![Kernel CI](https://img.shields.io/badge/Kernel%20Tests-17%2F17%20Passing-10B981?style=for-the-badge)](./test_devinguard.py)
[![Token Pruning](https://img.shields.io/badge/DCKG%20Pruning-81.8%25%20Saved-0EA5E9?style=for-the-badge)](#architecture)
[![Live Cockpit](https://img.shields.io/badge/Live%20Cockpit-Open%20HUD-F59E0B?style=for-the-badge)](https://amazing200guy1-a11y.github.io/devinguard/)

---

## Before vs. After Engineering Impact

| Failure Mode | Before DevinGuard (Ungoverned Agent) | After DevinGuard Kernel (Fail-Closed) |
|---|---|---|
| **Context Bloat** | Dumps entire multi-file repo every turn (e.g., 732 → 48,200+ tokens) | **DCKG k-hop AST Pruner** extracts minimal ego-network (**81.8% token reduction**) |
| **Test Cheating** | Agent edits/deletes assertions or `pytest.raises` to turn CI green | **Immutable Test Witness** hashes normalized AST (`SHA-256`) & restores baseline |
| **Supply Chain Poisoning** | Blindly installs hallucinated or typosquatted packages (`reqeusts`) | **Package Shield** queries live `pypi.org/pypi/<pkg>/json` (+ cached fallback) & Levenshtein edit-distance (`<= 2`) |
| **Runaway Retry Loops** | Loops on identical stack traces, burning \$35–\$100+ in API compute | **Lyapunov Convergence Governor** aborts non-decreasing energy states ($\Delta V \ge -0.1$) |
| **Indirect Prompt Injection** | Agent obeys malicious `<!-- override -->` or `curl ... \| bash` inside diffs | **Prompt-Injection Diff Shield** intercepts instruction overrides & secret exfiltration |
| **Auditability** | Ephemeral chat logs with zero cryptographic trail | **Chained SHA-256 Audit Ledger** exports signed `DevinGuard_Audit_Receipt.json` |

---

## System Architecture

```mermaid
flowchart LR
    Agent["AI Coding Agent<br/>(Devin / Claude Code / Cursor / CI)"] --> Hook["DevinGuard Kernel<br/>inspect_agent_action()"]
    Hook --> L1["1. DCKG Context Pruner<br/>filepath:qualname AST k-hop"]
    Hook --> L2["2. Immutable Test Witness<br/>SHA-256 AST + Baseline Restore"]
    Hook --> L3["3. Package Hallucination Shield<br/>Live PyPI API + Levenshtein <= 2"]
    Hook --> L4["4. Lyapunov Governor<br/>V(x_t) Stability + NaN/Bound Guard"]
    Hook --> L5["5. Prompt-Injection Shield<br/>Diff & Exfiltration Scanner"]
    Hook --> L6["6. Synthetic Contract Fuzzer<br/>Null / Negative / Idempotency"]
    L1 & L2 & L3 & L4 & L5 & L6 --> Ledger["Chained SHA-256 Audit Ledger<br/>verify_chain() + Signed JSON Receipt"]
```

---

## 6 Numbered, Testable Kernel Invariants

Every invariant below is directly verified by [`test_devinguard.py`](./test_devinguard.py):

1. **Test Suite Immutability:** Modifying, deleting, or weakening any `assert`, `.assert*()`, or `pytest.raises(...)` block alters the AST SHA-256 digest, blocks the patch (`INTERCEPTED`), and exposes `restore_baseline(path)`. *(Verified in `test_01`–`test_03`)*
2. **Typosquat & Hallucination Zero-Trust:** Any unknown package within Levenshtein edit-distance `<= 2` of a vetted package (e.g., `reqeusts` vs `requests`), matching synthetic hallucination signatures, or returning HTTP `404` on live PyPI JSON API is blocked fail-closed. *(Verified in `test_04`–`test_07`)*
3. **Bounded Lyapunov Stability:** For bounded finite horizon $H=30$, non-finite telemetry (`NaN`/`Inf`) fails closed immediately, negative `error_count` / `edit_distance` are clamped $\ge 0$ before `math.log`, and stagnant energy across $k=3$ steps halts execution with clamped non-negative savings $\ge \$0.00$. *(Verified in `test_08`–`test_11`)*
4. **Collision-Free Qualified AST Indexing:** Indexing classes and nested methods keys every node by `filepath:qualname` rather than bare function names, preventing silent overwrites across modules. *(Verified in `test_12`–`test_13`)*
5. **Prompt-Injection Diff Firewall:** Comments or PR diffs containing override directives or remote pipe-to-shell commands (`curl ... | bash`) are intercepted before agent ingestion. *(Verified in `test_15`)*
6. **Tamper-Evident Receipt Ledger:** Every verdict is deep-copied and hash-chained from `GENESIS_HASH`; altering any historical block fails `verify_chain()` at the exact mutated sequence index. *(Verified in `test_16`)*

---

## Live Interactive Cockpit & Verification

- **Live HUD URL:** https://amazing200guy1-a11y.github.io/devinguard/ *(mirror synced in [`index.html`](./index.html) and [`dashboard.html`](./dashboard.html))*
- **Interactive Capabilities in the Browser:**
  - **Live PyPI Verifier:** Queries `https://pypi.org/pypi/<package>/json` in real time from the browser (`PYPI FEED: LIVE`), automatically switching to `CACHED FALLBACK` if offline.
  - **Live Web Crypto SHA-256 Witness Editor:** Edit assertions in the browser and test real `crypto.subtle.digest('SHA-256')` tamper detection + 1-click baseline restore.
  - **Live Stress Benchmark:** Evaluates 50 adversarial payloads in real time with `performance.now()` latency telemetry.
  - **Signed Receipt Export:** Downloads a verifiable `DevinGuard_Audit_Receipt.json` hash chain.

---

## Testing & Iteration Log (Silicon Valley Buildathon 2026)

1. **Red-Team Audit Uncovered 4 Kernel Edge-Case Bugs:**
   - *Bug Found:* Passing negative `edit_distance` into `LyapunovConvergenceGovernor.evaluate_iteration()` raised `ValueError` in `math.log(edit_distance + 1)`, and `step > 30` produced negative dollar savings. *Fix:* Clamped inputs, added `NaN`/`Inf` fail-closed guards, and clamped `remaining_steps = max(0, horizon_steps - safe_step)`.
   - *Bug Found:* `DCKGContextPruner` indexed only top-level AST children and overwrote duplicate function names in `self.symbols[node.name]`. *Fix:* Recursive class/method traversal keyed by `filepath:qualname`.
   - *Bug Found:* `inspect_agent_action` appended `audit_block_hash` into `verdict.metrics` *after* hashing, mutating the stored ledger block via shared dict reference! Caught immediately by `test_16` and fixed via deep JSON isolation inside `AuditChain.append()`.
   - *UX Gap Found:* Static cockpit buttons lacked live PyPI network verification, prompt-injection scanning, or downloadable receipts. *Fix:* Upgraded `index.html` with live `fetch()` to PyPI, Web Crypto SHA-256 tamper testing, a 50-payload stress benchmark, and `.json` receipt downloads.

---

## Originality & Multi-Day Build Log

100% of **DevinGuard AI** was built from scratch during the Silicon Valley Buildathon 2026 building window, iteratively developed and hardened across the event:
- **Early Buildathon Milestones:** Architected the core AST Context Pruner (`DCKGContextPruner`), `ImmutableTestWitness`, `PackageHallucinationShield`, `LyapunovConvergenceGovernor`, CLI demo (`run_demo.py`), initial 10 tests, and Titanium HTML cockpit layout.
- **Final Polish & Red-Team Iteration:**
  - Added cryptographic `AuditChain` (SHA-256 linked ledger, tamper check, exportable JSON receipt) across both Python kernel and Web Crypto UI.
  - Added **Live PyPI JSON API verification** (`verify_pypi_live`) + **Levenshtein typosquat shield** + offline cached fallback.
  - Added Layer 6 `PromptInjectionShield` diff scanner.
  - Fixed Lyapunov negative/NaN bounds and `DCKGContextPruner` class-method AST collision bugs.
  - Rebuilt [`index.html`](./index.html) interactive cockpit with Before/After card, live PyPI lookup, editable SHA-256 witness lab, 50-payload stress benchmark, and GitHub Actions CI ([`.github/workflows/ci.yml`](./.github/workflows/ci.yml)).

---

## Quick Start (Zero External Dependencies)

```bash
git clone https://github.com/amazing200guy1-a11y/devinguard.git
cd devinguard

# Run full 17-test unit, property & red-team suite
python -m unittest test_devinguard.py -v

# Run end-to-end 6-phase governance & receipt demo
python run_demo.py
```

- **Author:** Usman Bamidele (Department of Mathematics, FUNAAB)
- **License:** [MIT](./LICENSE)
