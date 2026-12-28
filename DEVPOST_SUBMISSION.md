# Devpost Submission Copy — Silicon Valley Buildathon 2026

## Tagline (Short Pitch)
Zero-Trust Governance Kernel & 81.8% Context Accelerator for AI coding agents — stops test-tampering, live PyPI typosquats, prompt injections & runaway retry loops with SHA-256 receipts.

---

## Project Story (Paste Directly into Devpost "About the project")

## Inspiration

Autonomous software engineering agents (Devin, Claude Code, Cursor, Codex, and CI coding bots) represent a generational leap in software velocity. But as developers deploy them into real repositories, two critical failures keep breaking trust:

- **Context Bloat & Latency:** Dumping multi-file repositories into every prompt turn dilutes model attention, slows execution, and wastes API tokens on unrelated modules.
- **Silent Cheating, Supply-Chain Risk & Runaway Loops:** When an autonomous agent gets stuck on a failing test, it can delete or weaken assertions (`assert True`) to force CI green, hallucinate non-existent PyPI packages (`crypto-fast-hash-v2` or typosquats like `reqeusts`), follow hidden prompt-injection comments inside diffs, or burn compute credits retrying the exact same compiler error.

I built **DevinGuard AI** from scratch during this hackathon to pair a **token-pruning AST context accelerator** with an **unignorable, fail-closed zero-trust governance kernel** — verifiable both via CLI and live in the browser.

## What it does

**DevinGuard AI** operates as a **6-Layer Autonomous Engineering Cockpit & Runtime Governance Kernel**:

1. **DCKG AST Context Pruner (`filepath:qualname`):** Parses Python modules, classes, and nested methods into an attributed Directed Code Knowledge Graph and extracts the minimal $k$-hop dependency ego-network around the target symbol, cutting prompt footprint by **81.8%** in benchmarks without overwriting same-named symbols across files.
2. **Immutable Test Witness (`SHA-256` AST Lock):** Cryptographically fingerprints normalized `assert`, `.assert*()`, and `pytest.raises(...)` guards prior to agent execution. Any test weakening or assertion deletion triggers an instant fail-closed intercept and 1-click baseline rollback (`restore_baseline`).
3. **Package Hallucination & Typosquat Shield (Live PyPI API):** Combines synthetic hallucination signatures, **Levenshtein edit-distance (`<= 2`) typosquat detection**, and live lookups to `https://pypi.org/pypi/<pkg>/json` (degrading cleanly to an explicit `CACHED_SNAPSHOT_FALLBACK` mode when offline).
4. **Lyapunov Convergence Governor:** Applies control-theory energy stability ($\Delta V(x_t) < 0$) over error counts, edit distance, and stack-trace Shannon entropy to abort non-converging compiler loops before budgets burn down.
5. **Indirect Prompt-Injection Diff Shield:** Scans PR diffs and comments for instruction overrides and shell exfiltration payloads (`curl ... | bash`) before agents ingest them.
6. **Chained SHA-256 Audit Ledger & Contract Fuzzer:** Seals every governance verdict into an append-only `AuditChain` hash chain, generates boundary fuzzing contracts (nulls, negative drift, idempotency), and exports a verifiable signed `DevinGuard_Audit_Receipt.json`.

## How we built it

- **Zero-Dependency Kernel (`C++17` + `Python 3.12` stdlib):** Stack-only `Q16.16` `__int128` Lyapunov governor (`kernel/lyapunov_fixed.hpp`, compiled with `-Wall -Wextra -Werror`), JSON-RPC 2.0 stdio MCP server (`devinguard_mcp.py`), and pure Python `ast`, `hashlib`, `urllib.request`, and `unittest` — zero third-party runtime dependencies.
- **Cryptographic Verification & Audit Ledger:** Canonical JSON serialization + `SHA-256` hash-chaining in Python (`AuditChain`) mirrored in the browser cockpit via the **Web Crypto API (`crypto.subtle.digest`)**.
- **Interactive Titanium Web Cockpit (`index.html`):** Zero-install dark UI deployed on GitHub Pages featuring a **Before vs. After Impact Card**, live **PyPI JSON API verifier**, **Interactive Web Crypto Assertion Tamper Lab**, **Prompt-Injection Scanner**, **50-Payload Live Stress Benchmark**, and **1-Click Signed JSON Audit Receipt download**, wired to **GitHub Actions CI**.

## Challenges we ran into (Testing & Iteration)

Testing and red-teaming drove major architectural hardening during the buildathon:

1. **Red-Team Math Boundaries in Lyapunov Energy:** Passing negative `edit_distance` caused a `ValueError` in `math.log(edit_distance + 1)`, and steps past horizon `30` produced negative savings. Fixed with input clamping, `NaN`/`Inf` fail-closed aborts, and bounded horizon arithmetic (`remaining_steps = max(0, horizon_steps - safe_step)`).
2. **Class & Cross-File AST Symbol Collisions:** Early indexing mapped bare function names (`self.symbols[node.name]`), skipping class methods and overwriting duplicate names across modules. Rebuilt the AST walker recursively using unique `filepath:qualname` node keys.
3. **Subtle Hash-Chain Mutation Bug Caught by Unit Tests:** New automated test `test_16` exposed a shared-dict reference bug where attaching `audit_block_hash` to `verdict.metrics` *after* hashing altered the recorded block and broke `verify_chain()`. Resolved with canonical JSON deep-isolation inside `AuditChain.append()`.
4. **Live Browser Verification Instead of Mockups:** Replaced static dashboard simulation alerts with live browser `fetch()` queries against `pypi.org`, editable Web Crypto SHA-256 tamper verification, and downloadable `.json` receipts.

## Accomplishments that we're proud of

- **24/24 Passing Automated & Red-Team Tests:** `17` core/red-team Python tests + `2` MCP stdio tests (`~0.015s`), plus `5` strict `-Wall -Wextra -Werror` C++17 fixed-point kernel invariants, verified automatically via GitHub Actions CI.
- **Empirical 88.8% Real-Dataset Prompt Compression:** Verified across 11 real Python/stdlib modules (`542` qualified symbols indexed in `167 ms`, shrinking `106,932 -> 11,982` tokens via `benchmark_empirical.py`), alongside real live `pypi.org` HTTP 404 hallucination catches.
- **Sub-Millisecond Stress Throughput:** Evaluates 50 adversarial package payloads in **`3.21 ms` (`15,585 ops/sec`)** in the Python kernel and **`4.20 ms` (`11,905 ops/sec`)** inside the live browser cockpit.
- **Real Live PyPI + Web Crypto Proof:** Judges can test live `pypi.org` package checks, edit assertions to trip SHA-256 rollback protection, and download a chained JSON audit receipt directly from the GitHub Pages HUD.

## What we learned

Autonomous coding agents rarely fail from lack of reasoning power—they fail when raw repositories flood their context window and runtime guardrails are optional. Enforcing topological context bounds alongside mathematical control-theory stability and tamper-evident cryptography turns governance from a noisy warning into an automatic safety guarantee.

## What's next for DevinGuard AI

- **IDE Sentinel Extension:** Real-time VS Code and JetBrains status bar telemetry backed by local `AuditChain` receipts.
- **Direct Coding Agent Webhooks:** Plug-and-play pre-execution hooks for Devin, Claude Code CLI, and GitHub Pull Request bots.
- **Multi-Language AST Kernels:** Extending `filepath:qualname` ego-network pruning and invariant witnesses to TypeScript, Rust, and Go using Tree-sitter.

---

## Build Timeline & Checklist Fields
- **Built Within Silicon Valley Buildathon 2026:** Built 100% from scratch during this multi-day hackathon window (`New` project).
- **GitHub:** https://github.com/amazing200guy1-a11y/devinguard
- **Live Cockpit:** https://amazing200guy1-a11y.github.io/devinguard/
- **Video Demo:** https://youtu.be/wuwcAJM9CbY
