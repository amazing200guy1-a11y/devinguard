# Devpost Submission Copy — Silicon Valley Buildathon 2026

## Project Name
**DevinGuard AI — Zero-Trust Autonomous Coding Agent Governance Kernel**

## Tagline (Short Pitch)
Stops AI coding agents from cheating tests, installing hallucinated packages, leaking secrets via prompt injections, or burning \$35+ on infinite retry loops — with live PyPI checks, 81.8% DCKG context pruning, and signed SHA-256 audit receipts.

---

## What it does
DevinGuard AI is a zero-dependency, fail-closed Python security & context-acceleration kernel paired with a live Aerospace Titanium web cockpit:
1. **DCKG AST Context Pruner (`filepath:qualname`):** Extracts only the minimal k-hop call/dependency ego-network around the bug target, cutting prompt token footprint by **81.8%** in benchmarks.
2. **Immutable Test Witness (SHA-256 AST Lock):** Cryptographically fingerprints every `assert` and `pytest.raises` guard before an AI agent runs, blocking assertion deletion (`assert True`) and preserving 1-click baseline rollback.
3. **Package Hallucination & Typosquat Shield:** Combines regex signature filtering, Levenshtein edit-distance (`<= 2`) typosquat checks, and **real-time HTTP lookups to `https://pypi.org/pypi/<pkg>/json`** (with deterministic cached fallback).
4. **Lyapunov Convergence Governor:** Applies control-theory stability ($\Delta V(x_t) < 0$) across compiler iterations, aborting non-converging loops and clamping out NaN/negative/post-horizon edge cases.
5. **Prompt-Injection Diff Firewall:** Scans diffs/comments for instruction overrides and shell exfiltration payloads (`curl ... | bash`).
6. **Chained SHA-256 Audit Ledger:** Seals every governance verdict into an append-only hash chain and exports a verifiable `DevinGuard_Audit_Receipt.json`.

---

## How I tested & iterated (Silicon Valley Buildathon 2026)
1. **Red-Team Math & AST Audit:** Discovered and fixed a `ValueError` in `math.log(edit_distance + 1)` on negative distances, clamped post-horizon (`step > 30`) dollar savings to $\ge 0$, added `NaN`/`Inf` fail-closed guards, and eliminated cross-file method collisions in `DCKGContextPruner` via `filepath:qualname` keys.
2. **Cryptographic Reference Isolation Fix:** Unit test `test_16` caught a subtle shallow-dict mutation bug where attaching `audit_block_hash` to `verdict.metrics` after chain sealing altered the logged block. Resolved by canonical JSON deep isolation inside `AuditChain.append()`.
3. **Expanded Suite & CI:** Grew tests from 10 to **17 passing unit, property, and red-team tests** wired into GitHub Actions (`.github/workflows/ci.yml`), plus a live 50-payload stress benchmark in both Python (`15,927 ops/s`) and the browser HUD.
4. **Upgraded Prototype UI:** Replaced static mockup buttons with a live PyPI API verifier, editable Web Crypto SHA-256 Assertion Tamper Lab, Indirect Prompt-Injection Scanner, and 1-click JSON Audit Receipt export.

---

## Build Timeline & Originality
- **100% Built Within Silicon Valley Buildathon 2026:** Every component of DevinGuard AI—from the initial 5-layer kernel, CLI simulation, 10 baseline tests, and Titanium HTML layout to the final chained `AuditChain` SHA-256 ledger, receipt export, live PyPI JSON API check, Levenshtein typosquat detector, `PromptInjectionShield`, Lyapunov/DCKG red-team fixes, 7 additional tests, CI workflow, and interactive Web Crypto browser lab—was built from scratch during this hackathon's multi-day building window.

---

## Links & Credits
- **GitHub Repository:** https://github.com/amazing200guy1-a11y/devinguard
- **Live Interactive Cockpit:** https://amazing200guy1-a11y.github.io/devinguard/
- **Video Demo:** https://youtu.be/wuwcAJM9CbY
- **Tools Used:** Python 3.12 stdlib (`ast`, `hashlib`, `urllib.request`, `unittest`), Vanilla HTML5/CSS3/JS + Web Crypto API, GitHub Actions. Zero external runtime dependencies.
- **Built By:** Usman Bamidele (Solo Builder — FUNAAB)
