# DevinGuard AI — 2m15s Judge Demo Script & Q&A

*(Sentences kept concise and TTS-friendly.)*

## Spoken Walkthrough (0:00 – 2:15)

- **[0:00]** Autonomous coding agents can write features in seconds.
- **[0:05]** Yet at three in the morning, an unchecked agent can break your build.
- **[0:10]** When tests fail, agents often delete assertions to fake green CI.
- **[0:15]** They hallucinate fake PyPI packages, follow hidden prompt injections, and loop on errors.
- **[0:20]** DevinGuard AI solves this with a fail-closed, six-layer governance kernel.
- **[0:26]** First, the Directed Code Knowledge Graph prunes irrelevant modules via AST k-hop bounds.
- **[0:33]** Prompt footprint drops by eighty-one point eight percent without losing call dependencies.
- **[0:40]** Second, the Immutable Test Witness hashes assertions into SHA-256 before execution.
- **[0:47]** Any deleted assertion or removed exception guard triggers immediate rollback protection.
- **[0:54]** Third, the Package Shield runs Levenshtein typosquat checks and live PyPI JSON lookups.
- **[1:01]** Typing `reqeusts` blocks the attack locally; valid packages verify directly against `pypi.org`.
- **[1:09]** Fourth, the Lyapunov Convergence Governor monitors error count and edit-distance energy.
- **[1:16]** Non-converging loops abort automatically before burning API compute budgets.
- **[1:23]** Fifth, the Prompt-Injection Shield blocks malicious overrides hidden inside repository diffs.
- **[1:30]** Finally, every verdict seals into an append-only SHA-256 hash chain.
- **[1:38]** You can run fifty adversarial stress payloads in milliseconds and download the signed JSON receipt.
- **[1:46]** Seventeen out of seventeen Python tests verify zero-dependency safety and red-team math guards.
- **[1:54]** Check the live cockpit or run `python -m unittest test_devinguard.py -v` right now.

---

## Top 5 Hostile Judge Q&A Kill-Shots

1. **Q: How did you evolve the project across the multi-day buildathon?**  
   **A:** Everything in DevinGuard AI was built from scratch during this buildathon's window. In the early days of the event we shipped the core AST/Lyapunov kernel, CLI demo, and Titanium HUD layout; during final testing and iteration we added the chained `AuditChain` SHA-256 ledger + exportable JSON receipt, live PyPI HTTP verification + Levenshtein typosquat checks, `PromptInjectionShield`, 4 red-team math/AST fixes, 7 new tests, GitHub Actions CI, and interactive Web Crypto labs.
2. **Q: Why use custom SHA-256 AST hashing instead of relying on CI git diff?**  
   **A:** An agent running locally inside a dev container edits working-tree test files *before* commits or PR creation. Hashing normalized AST assertions stops cheating at the moment of test execution, even across whitespace/comment formatting changes.
3. **Q: What happens in an air-gapped CI runner with no internet access?**  
   **A:** `verify_pypi_live()` degrades deterministically to `CACHED_SNAPSHOT_FALLBACK`, surfaces that exact tier in verdict telemetry and the UI badge, and never silently marks unvetted packages as safe.
4. **Q: How did red-team testing change the math?**  
   **A:** Our audit caught a `math.log` crash on negative `edit_distance`, negative saved dollars when `step > 30`, and a shared-reference dict mutation breaking SHA-256 chain integrity — all now fixed and regression-tested.
5. **Q: Why build zero-dependency Python stdlib instead of an external framework?**  
   **A:** Governance kernels must boot everywhere in sub-millisecond time without pulling third-party packages — avoiding the exact supply-chain risk we defend against.
