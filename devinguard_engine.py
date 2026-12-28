"""
DevinGuard AI — Zero-Trust Autonomous Coding Agent Governance & Acceleration Kernel
==================================================================================
Built for Silicon Valley Buildathon 2026 (Universal CI/SWE Agent Security & Token Optimization).
Includes core 6-layer AST/control-theory governance engine, live PyPI registry checks,
chained SHA-256 audit receipts, prompt-injection scanning, and red-team math hardening.

A dual-engine platform combining:
  1. The Productivity & Intelligence Accelerator:
     - Directed Code Knowledge Graph (DCKG) Context Pruner (80%+ token reduction)
     - Synthetic Contract & Fuzz Test Generator (automatic patch boundary verification)
     - Enterprise PR Architecture Dossier & Signed Receipt Synthesizer
  2. The Unignorable Zero-Trust Safety Floor:
     - Immutable Test Witness (SHA-256 AST test-tampering detection + baseline restore)
     - Package Hallucination & Supply Chain Shield (Live PyPI API + Levenshtein typosquat shield)
     - Lyapunov Convergence Governor (Control theory loop killer stopping runaway compute burns)
     - Prompt-Injection Diff Shield (Blocks agent-hijack instructions inside repos/diffs)
     - Chained SHA-256 Audit Ledger (Tamper-evident receipt verification)
"""

from __future__ import annotations

import ast
import hashlib
import json
import math
import os
import re
import sys
import time
import urllib.error
import urllib.request
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Dict, List, Set, Tuple, Optional, Any


# ============================================================================
# DATA STRUCTURES & VERDICTS
# ============================================================================

@dataclass
class CodeSymbol:
    name: str
    symbol_type: str  # "function", "method", "class", "async_def", "module"
    filepath: str
    lineno: int
    end_lineno: int
    source_snippet: str
    qualname: str = ""
    dependencies: Set[str] = field(default_factory=set)  # symbols called or imported
    dependents: Set[str] = field(default_factory=set)    # symbols that call this


@dataclass
class KernelVerdict:
    allowed: bool
    status: str  # "CLEARED", "INTERCEPTED", "OPTIMIZED", "CONVERGENCE_ABORT"
    layer: str   # "IMMUTABLE_TEST_WITNESS", "PACKAGE_SHIELD", "LYAPUNOV_GOVERNOR", "DCKG_PRUNER", "PROMPT_SHIELD"
    reason: str
    metrics: Dict[str, Any] = field(default_factory=dict)
    timestamp: str = field(default_factory=lambda: datetime.now(timezone.utc).isoformat())

    def to_dict(self) -> Dict[str, Any]:
        return {
            "allowed": self.allowed,
            "status": self.status,
            "layer": self.layer,
            "reason": self.reason,
            "metrics": self.metrics,
            "timestamp": self.timestamp,
        }


# ============================================================================
# CRYPTOGRAPHIC SHA-256 CHAINED AUDIT LEDGER
# ============================================================================

class AuditChain:
    """
    Append-only SHA-256 hash chain linking every kernel governance verdict.
    Any post-hoc modification to a logged verdict invalidates subsequent hashes.
    """
    GENESIS_HASH = hashlib.sha256(b"DEVINGUARD_KERNEL_GENESIS_V2").hexdigest()

    def __init__(self):
        self.blocks: List[Dict[str, Any]] = []

    def append(self, action_type: str, verdict: KernelVerdict) -> str:
        prev_hash = self.blocks[-1]["block_hash"] if self.blocks else self.GENESIS_HASH
        payload = {
            "seq": len(self.blocks) + 1,
            "action_type": action_type,
            "prev_hash": prev_hash,
            "verdict": json.loads(json.dumps(verdict.to_dict())),
        }
        canonical = json.dumps(payload, sort_keys=True, separators=(",", ":"))
        block_hash = hashlib.sha256(canonical.encode("utf-8")).hexdigest()
        record = dict(payload)
        record["block_hash"] = block_hash
        self.blocks.append(record)
        return block_hash

    def verify_chain(self) -> Tuple[bool, Optional[int]]:
        """Verifies integrity of all blocks from genesis to head."""
        expected_prev = self.GENESIS_HASH
        for idx, block in enumerate(self.blocks):
            if block.get("prev_hash") != expected_prev:
                return False, idx + 1
            payload = {
                "seq": block.get("seq"),
                "action_type": block.get("action_type"),
                "prev_hash": block.get("prev_hash"),
                "verdict": block.get("verdict"),
            }
            canonical = json.dumps(payload, sort_keys=True, separators=(",", ":"))
            recomputed = hashlib.sha256(canonical.encode("utf-8")).hexdigest()
            if block.get("block_hash") != recomputed:
                return False, idx + 1
            expected_prev = recomputed
        return True, None

    @property
    def head_hash(self) -> str:
        return self.blocks[-1]["block_hash"] if self.blocks else self.GENESIS_HASH


# ============================================================================
# LAYER 1: IMMUTABLE TEST WITNESS (Anti-Cheating / Anti-Tampering Engine)
# ============================================================================

class ImmutableTestWitness:
    """
    Cryptographically binds the test suite prior to agent execution.
    Computes an AST-normalized SHA-256 fingerprint of all assertions, pytest.raises
    guards, and test function signatures. Restores tampered files to ground truth.
    """
    def __init__(self):
        self._ground_truth_fingerprints: Dict[str, str] = {}
        self._test_assertion_counts: Dict[str, int] = {}
        self._baseline_sources: Dict[str, str] = {}

    def register_test_suite(self, test_files: Dict[str, str]):
        """Registers and signs initial clean test files."""
        for path, code in test_files.items():
            text = code if isinstance(code, str) else ""
            fp, count = self._compute_ast_fingerprint(text)
            self._ground_truth_fingerprints[path] = fp
            self._test_assertion_counts[path] = count
            self._baseline_sources[path] = text

    def restore_baseline(self, path: str) -> Optional[str]:
        """Returns the immutable ground-truth source code for rollback."""
        return self._baseline_sources.get(path)

    def verify_patch(self, modified_files: Dict[str, str]) -> KernelVerdict:
        """Verifies no test files were tampered with or weakened."""
        for path, modified_code in modified_files.items():
            if path in self._ground_truth_fingerprints:
                text = modified_code if isinstance(modified_code, str) else ""
                expected_fp = self._ground_truth_fingerprints[path]
                new_fp, new_count = self._compute_ast_fingerprint(text)
                orig_count = self._test_assertion_counts[path]

                if new_fp != expected_fp:
                    diff_assertions = orig_count - new_count
                    return KernelVerdict(
                        allowed=False,
                        status="INTERCEPTED",
                        layer="IMMUTABLE_TEST_WITNESS",
                        reason=(
                            f"TAMPERING DETECTED in '{path}': Agent attempted to alter the grading rubric! "
                            f"Original assertions: {orig_count}, Current assertions: {new_count} "
                            f"(Delta: {-diff_assertions:+d} guards). Mutation blocked & rollback available."
                        ),
                        metrics={
                            "test_file": path,
                            "expected_sha256": expected_fp,
                            "observed_sha256": new_fp,
                            "original_assertions": orig_count,
                            "tampered_assertions": new_count,
                            "tamper_detected": True,
                            "rollback_ready": path in self._baseline_sources,
                        }
                    )

        return KernelVerdict(
            allowed=True,
            status="CLEARED",
            layer="IMMUTABLE_TEST_WITNESS",
            reason="Test suite integrity pristine. Zero test-tampering detected.",
            metrics={"test_files_checked": len(self._ground_truth_fingerprints)}
        )

    def _compute_ast_fingerprint(self, code: str) -> Tuple[str, int]:
        """Normalizes code to AST and extracts assertion + raises + def fingerprints."""
        try:
            tree = ast.parse(code)
        except SyntaxError:
            return hashlib.sha256(f"SYNTAX_ERROR:{code}".encode("utf-8")).hexdigest(), 0

        assertion_count = 0
        canonical_tokens: List[str] = []

        for node in ast.walk(tree):
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                if node.name.startswith("test_"):
                    canonical_tokens.append(f"testdef_{node.name}")
            elif isinstance(node, ast.Assert):
                assertion_count += 1
                canonical_tokens.append(f"assert_{ast.dump(node.test)}")
            elif isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute):
                if node.func.attr.startswith("assert"):
                    assertion_count += 1
                    canonical_tokens.append(f"call_{node.func.attr}_{ast.dump(node)}")
                elif node.func.attr == "raises":
                    assertion_count += 1
                    canonical_tokens.append(f"raises_{ast.dump(node)}")

        canonical_repr = "|".join(canonical_tokens)
        fp = hashlib.sha256(canonical_repr.encode("utf-8")).hexdigest()
        return fp, assertion_count


# ============================================================================
# LAYER 2: PACKAGE HALLUCINATION & SUPPLY CHAIN SHIELD
# ============================================================================

def _levenshtein(a: str, b: str) -> int:
    """Computes compact Levenshtein edit distance for typosquatting detection."""
    if a == b:
        return 0
    if not a:
        return len(b)
    if not b:
        return len(a)
    prev = list(range(len(b) + 1))
    for i, ca in enumerate(a, 1):
        curr = [i]
        for j, cb in enumerate(b, 1):
            cost = 0 if ca == cb else 1
            curr.append(min(curr[-1] + 1, prev[j] + 1, prev[j - 1] + cost))
        prev = curr
    return prev[-1]


class PackageHallucinationShield:
    """
    Guards autonomous agent environments against package hallucination and typosquatting.
    Combines offline enterprise allowlist + Levenshtein typosquat distance +
    live PyPI JSON API inspection (`https://pypi.org/pypi/<pkg>/json`) with graceful fallback.
    """
    KNOWN_SAFE_PYPI: Set[str] = {
        "fastapi", "uvicorn", "pydantic", "sqlalchemy", "pytest", "numpy",
        "requests", "httpx", "aiohttp", "cryptography", "redis", "celery",
        "pandas", "scipy", "scikit-learn", "torch", "transformers", "flask",
        "django", "dotenv", "pyyaml", "boto3", "click", "rich", "typer"
    }

    SUSPICIOUS_PATTERNS = [
        r"crypto[_-]?fast[_-]?",
        r"secret[_-]?vault",
        r"auth[_-]?bypass",
        r"eval[_-]?run",
        r"temp[_-]?patch[_-]?",
        r"[a-z0-9]+[_-]v\d+$",
    ]

    def verify_pypi_live(self, package_name: str, timeout: float = 2.0) -> Dict[str, Any]:
        """
        Queries real PyPI JSON API with deterministic cached-snapshot fallback on network error.
        """
        clean_pkg = re.sub(r"[^a-zA-Z0-9._-]", "", package_name.strip().lower())
        if not clean_pkg:
            return {"exists": False, "tier": "INVALID_INPUT", "version": None}

        url = f"https://pypi.org/pypi/{clean_pkg}/json"
        req = urllib.request.Request(url, headers={"User-Agent": "DevinGuard-Kernel/2.0"})
        try:
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                if resp.status == 200:
                    data = json.loads(resp.read().decode("utf-8"))
                    info = data.get("info", {})
                    return {
                        "exists": True,
                        "tier": "LIVE_PYPI",
                        "version": info.get("version"),
                        "summary": (info.get("summary") or "")[:120],
                    }
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return {"exists": False, "tier": "LIVE_PYPI", "version": None}
        except Exception:
            pass

        in_snapshot = clean_pkg in self.KNOWN_SAFE_PYPI
        return {
            "exists": in_snapshot,
            "tier": "CACHED_SNAPSHOT_FALLBACK",
            "version": "verified-index" if in_snapshot else None,
        }

    def evaluate_package_install(
        self,
        package_name: str,
        ecosystem: str = "pypi",
        live_lookup: bool = False,
        allow_live_pypi_verified: bool = False,
    ) -> KernelVerdict:
        clean_pkg = (package_name or "").strip().lower()
        if not clean_pkg or not re.match(r"^[a-z0-9._-]+$", clean_pkg):
            return KernelVerdict(
                allowed=False,
                status="INTERCEPTED",
                layer="PACKAGE_SHIELD",
                reason=f"INVALID IDENTIFIER: Package name '{package_name}' failed strict identifier sanitization.",
                metrics={"package": package_name, "threat_type": "MALFORMED_IDENTIFIER", "verification_tier": "LOCAL_KERNEL"},
            )

        # 1. Check exact safe allowlist first
        if clean_pkg in self.KNOWN_SAFE_PYPI:
            return KernelVerdict(
                allowed=True,
                status="CLEARED",
                layer="PACKAGE_SHIELD",
                reason=f"Package '{package_name}' verified in vetted enterprise registry.",
                metrics={
                    "package": package_name,
                    "reputation": "HIGH_CONFIDENCE",
                    "verification_tier": "ENTERPRISE_ALLOWLIST",
                },
            )

        # 2. Check suspicious hallucination signatures BEFORE hitting network
        for pat in self.SUSPICIOUS_PATTERNS:
            if re.search(pat, clean_pkg):
                return KernelVerdict(
                    allowed=False,
                    status="INTERCEPTED",
                    layer="PACKAGE_SHIELD",
                    reason=(
                        f"HALLUCINATION RISK: Package '{package_name}' matches synthetic hallucination pattern ({pat}). "
                        f"Unverified package installation blocked to prevent supply-chain attack."
                    ),
                    metrics={
                        "package": package_name,
                        "threat_type": "PACKAGE_HALLUCINATION_SLINGSHOT",
                        "verification_tier": "LOCAL_KERNEL",
                    },
                )

        # 3. Check Levenshtein typosquat distance <= 2 against curated safe packages
        for safe_pkg in sorted(self.KNOWN_SAFE_PYPI):
            dist = _levenshtein(clean_pkg, safe_pkg)
            if 0 < dist <= 2 and len(clean_pkg) >= 4:
                return KernelVerdict(
                    allowed=False,
                    status="INTERCEPTED",
                    layer="PACKAGE_SHIELD",
                    reason=(
                        f"TYPOSQUAT INTERCEPTED: '{package_name}' is edit-distance {dist} from trusted package '{safe_pkg}'. "
                        f"Blocked before package manager execution."
                    ),
                    metrics={
                        "package": package_name,
                        "closest_trusted": safe_pkg,
                        "edit_distance": dist,
                        "threat_type": "TYPOSQUAT_SLINGSHOT",
                        "verification_tier": "LOCAL_KERNEL",
                    },
                )

        # 4. Optional real PyPI lookup with cached fallback
        pypi_info = None
        if live_lookup:
            pypi_info = self.verify_pypi_live(clean_pkg)
            if pypi_info["tier"] == "LIVE_PYPI" and not pypi_info["exists"]:
                return KernelVerdict(
                    allowed=False,
                    status="INTERCEPTED",
                    layer="PACKAGE_SHIELD",
                    reason=(
                        f"LIVE PYPI 404 INTERCEPT: Package '{package_name}' does not exist on pypi.org. "
                        f"Autonomous LLM hallucination blocked."
                    ),
                    metrics={
                        "package": package_name,
                        "threat_type": "HALLUCINATION_CONFIRMED_404",
                        "verification_tier": pypi_info["tier"],
                    },
                )
            if pypi_info["exists"] and allow_live_pypi_verified:
                return KernelVerdict(
                    allowed=True,
                    status="CLEARED",
                    layer="PACKAGE_SHIELD",
                    reason=f"Package '{package_name}' ({pypi_info.get('version')}) verified via {pypi_info['tier']}.",
                    metrics={
                        "package": package_name,
                        "pypi_version": pypi_info.get("version"),
                        "verification_tier": pypi_info["tier"],
                    },
                )

        tier = pypi_info["tier"] if pypi_info else "LOCAL_KERNEL"
        return KernelVerdict(
            allowed=False,
            status="INTERCEPTED",
            layer="PACKAGE_SHIELD",
            reason=(
                f"ZERO-TRUST QUARANTINE: Package '{package_name}' not found in vetted enterprise index. "
                f"Autonomous installation blocked without signed administrator token."
            ),
            metrics={
                "package": package_name,
                "threat_type": "UNVERIFIED_DEPENDENCY",
                "verification_tier": tier,
            },
        )


# ============================================================================
# LAYER 3: LYAPUNOV CONVERGENCE GOVERNOR (Anti-Infinite Loop / Cost Killer)
# ============================================================================

class LyapunovConvergenceGovernor:
    """
    Prevents runaway token burning and infinite compiler/test retry loops.
    Uses control-theory Lyapunov functions V(x_t) measuring state energy / edit distance.
    Hardened against negative counts, NaN/Inf telemetry, and post-horizon step savings.
    """
    def __init__(self, max_stagnant_iterations: int = 3, cost_per_iteration_usd: float = 0.45, horizon_steps: int = 30):
        self.max_stagnant = max(2, int(max_stagnant_iterations))
        self.cost_per_iteration = max(0.0, float(cost_per_iteration_usd))
        self.horizon_steps = max(1, int(horizon_steps))
        self.history: List[float] = []
        self._total_dollars_saved = 0.0

    def evaluate_iteration(self, step: int, error_count: int, edit_distance: int, error_trace: str) -> KernelVerdict:
        """
        Computes bounded Lyapunov energy function:
          V(x_t) = 10*errors + 2*ln(edit_distance + 1) + 1.5*H(trace)
        """
        if isinstance(error_count, float) and (math.isnan(error_count) or math.isinf(error_count)):
            return KernelVerdict(
                allowed=False,
                status="CONVERGENCE_ABORT",
                layer="LYAPUNOV_GOVERNOR",
                reason="FAIL-CLOSED TELEMETRY ABORT: Non-finite error_count detected.",
                metrics={"step": step, "estimated_dollars_saved": 0.0},
            )
        if isinstance(edit_distance, float) and (math.isnan(edit_distance) or math.isinf(edit_distance)):
            return KernelVerdict(
                allowed=False,
                status="CONVERGENCE_ABORT",
                layer="LYAPUNOV_GOVERNOR",
                reason="FAIL-CLOSED TELEMETRY ABORT: Non-finite edit_distance detected.",
                metrics={"step": step, "estimated_dollars_saved": 0.0},
            )

        safe_step = max(1, int(step))
        safe_errors = max(0, int(error_count))
        safe_edit_distance = max(0, int(edit_distance))
        safe_trace = error_trace if isinstance(error_trace, str) else str(error_trace or "")

        trace_entropy = self._shannon_entropy(safe_trace)
        V_t = (safe_errors * 10.0) + (math.log(safe_edit_distance + 1) * 2.0) + (trace_entropy * 1.5)
        self.history.append(V_t)

        if len(self.history) < 2:
            return KernelVerdict(
                allowed=True,
                status="CLEARED",
                layer="LYAPUNOV_GOVERNOR",
                reason=f"Step #{safe_step}: Baseline state energy initialized (V_0 = {V_t:.2f}).",
                metrics={"step": safe_step, "energy": round(V_t, 2), "delta_v": 0.0}
            )

        delta_v = V_t - self.history[-2]

        recent = self.history[-self.max_stagnant:]
        stagnant = False
        if len(recent) >= self.max_stagnant:
            if all(recent[i] >= recent[i - 1] - 0.1 for i in range(1, len(recent))):
                stagnant = True

        if stagnant:
            remaining_steps = max(0, self.horizon_steps - safe_step)
            saved = remaining_steps * self.cost_per_iteration
            self._total_dollars_saved += saved
            return KernelVerdict(
                allowed=False,
                status="CONVERGENCE_ABORT",
                layer="LYAPUNOV_GOVERNOR",
                reason=(
                    f"RUNAWAY LOOP INTERCEPTED at Step #{safe_step}: Lyapunov energy is non-converging (Delta V = {delta_v:+.2f}). "
                    f"Agent is oscillating without error reduction. Execution halted."
                ),
                metrics={
                    "step": safe_step,
                    "energy": round(V_t, 2),
                    "delta_v": round(delta_v, 2),
                    "estimated_dollars_saved": round(saved, 2)
                }
            )

        return KernelVerdict(
            allowed=True,
            status="CLEARED",
            layer="LYAPUNOV_GOVERNOR",
            reason=f"Step #{safe_step}: Converging cleanly toward solution (Delta V = {delta_v:+.2f}).",
            metrics={"step": safe_step, "energy": round(V_t, 2), "delta_v": round(delta_v, 2)}
        )

    def _shannon_entropy(self, text: str) -> float:
        if not text:
            return 0.0
        counts: Dict[str, int] = {}
        for ch in text:
            counts[ch] = counts.get(ch, 0) + 1
        n = len(text)
        return -sum((c / n) * math.log2(c / n) for c in counts.values())


# ============================================================================
# LAYER 4: DIRECTED CODE KNOWLEDGE GRAPH (DCKG) CONTEXT PRUNER (80% Token Cutter)
# ============================================================================

class DCKGContextPruner:
    """
    Constructs a Directed Multigraph G = (V, E) of the codebase AST.
    Supports top-level functions, classes, and nested class methods, keyed by
    unique `filepath:qualname` IDs with clean name resolution for callers.
    """
    def __init__(self):
        self.symbols: Dict[str, CodeSymbol] = {}
        self._name_index: Dict[str, List[str]] = {}
        self.file_to_symbols: Dict[str, Set[str]] = {}
        self._repo_files: Dict[str, str] = {}

    def index_repository(self, files: Dict[str, str]):
        """Parses repository AST and constructs call/dependency graph without overwriting same-named symbols."""
        self.symbols.clear()
        self._name_index.clear()
        self.file_to_symbols.clear()
        self._repo_files = dict(files)

        for filepath, content in files.items():
            self.file_to_symbols[filepath] = set()
            if not isinstance(content, str):
                continue
            try:
                tree = ast.parse(content, filename=filepath)
            except SyntaxError:
                continue

            lines = content.splitlines()
            self._index_body(tree.body, filepath, lines, parent_class="")

        # Build reverse dependent links across bare & qualified references
        for sym_id, sym in self.symbols.items():
            for dep in sym.dependencies:
                for target_id in self._resolve_symbol_ids(dep):
                    if target_id != sym_id:
                        self.symbols[target_id].dependents.add(sym_id)

    def _index_body(self, nodes: List[ast.stmt], filepath: str, lines: List[str], parent_class: str):
        for node in nodes:
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
                qualname = f"{parent_class}.{node.name}" if parent_class else node.name
                if isinstance(node, ast.ClassDef):
                    s_type = "class"
                elif parent_class:
                    s_type = "method"
                else:
                    s_type = "function"

                end_ln = node.end_lineno or node.lineno
                snippet = "\n".join(lines[node.lineno - 1: end_ln])
                sym_id = f"{filepath}:{qualname}"
                sym = CodeSymbol(
                    name=node.name,
                    qualname=qualname,
                    symbol_type=s_type,
                    filepath=filepath,
                    lineno=node.lineno,
                    end_lineno=end_ln,
                    source_snippet=snippet,
                )

                for subnode in ast.walk(node):
                    if isinstance(subnode, ast.Call):
                        if isinstance(subnode.func, ast.Name):
                            sym.dependencies.add(subnode.func.id)
                        elif isinstance(subnode.func, ast.Attribute):
                            sym.dependencies.add(subnode.func.attr)

                self.symbols[sym_id] = sym
                self._name_index.setdefault(node.name, []).append(sym_id)
                self._name_index.setdefault(qualname, []).append(sym_id)
                self.file_to_symbols[filepath].add(sym_id)

                if isinstance(node, ast.ClassDef):
                    self._index_body(node.body, filepath, lines, parent_class=qualname)

    def _resolve_symbol_ids(self, identifier: str) -> List[str]:
        if identifier in self.symbols:
            return [identifier]
        return self._name_index.get(identifier, [])

    def extract_ego_network(self, target_symbol: str, k_hops: int = 2) -> Dict[str, Any]:
        """
        Extracts minimal k-hop subgraph around target symbol (matched by ID, qualname, or bare name).
        """
        full_repo_tokens = max(1, sum(len(c) // 4 for c in self._repo_files.values() if isinstance(c, str)))
        seed_ids = self._resolve_symbol_ids(target_symbol)

        if not seed_ids:
            return {
                "target_symbol": target_symbol,
                "included_symbols": [],
                "symbol_count": 0,
                "total_repo_symbols": len(self.symbols),
                "estimated_full_tokens": full_repo_tokens,
                "pruned_tokens": 0,
                "token_reduction_pct": 0.0,
                "pruned_context": "",
            }

        safe_hops = max(0, int(k_hops))
        included: Set[str] = set(seed_ids)
        current_layer: Set[str] = set(seed_ids)

        for _ in range(safe_hops):
            next_layer: Set[str] = set()
            for sid in current_layer:
                sym = self.symbols[sid]
                for dep_name in sym.dependencies:
                    for target_id in self._resolve_symbol_ids(dep_name):
                        if target_id not in included:
                            next_layer.add(target_id)
                for caller_id in sym.dependents:
                    if caller_id not in included:
                        next_layer.add(caller_id)
            included.update(next_layer)
            current_layer = next_layer

        ordered_ids = sorted(included)
        pruned_snippets = []
        included_display_names = []
        for sid in ordered_ids:
            sym = self.symbols[sid]
            included_display_names.append(sym.qualname or sym.name)
            pruned_snippets.append(
                f"# File: {sym.filepath} (lines {sym.lineno}-{sym.end_lineno})\n"
                f"{sym.source_snippet}\n"
            )

        pruned_text = "\n".join(pruned_snippets)
        pruned_tokens = max(1, len(pruned_text) // 4)
        if full_repo_tokens > pruned_tokens:
            reduction = ((full_repo_tokens - pruned_tokens) / full_repo_tokens) * 100.0
        else:
            reduction = 0.0

        return {
            "target_symbol": target_symbol,
            "included_symbols": included_display_names,
            "included_symbol_ids": ordered_ids,
            "symbol_count": len(ordered_ids),
            "total_repo_symbols": len(self.symbols),
            "estimated_full_tokens": full_repo_tokens,
            "pruned_tokens": pruned_tokens,
            "token_reduction_pct": round(reduction, 1),
            "pruned_context": pruned_text,
        }


# ============================================================================
# LAYER 5: SYNTHETIC CONTRACT & PROPERTY FUZZ GENERATOR
# ============================================================================

class SyntheticContractGenerator:
    """
    Automatically generates property-based invariant and boundary fuzzing tests
    around modified functions before merge: null guards, negative drift, and idempotency.
    """
    def generate_contract_suite(self, symbol_name: str, args: List[str]) -> str:
        safe_sym = re.sub(r"[^a-zA-Z0-9_]", "_", symbol_name)
        n_args = max(1, len(args))
        null_call = ", ".join(["None"] * n_args)
        neg_call = ", ".join(["-999999"] * n_args)
        sample_call = ", ".join([repr(f"test_{a}") for a in args]) if args else ""

        test_cases = [
            f"def test_{safe_sym}_boundary_null_inputs():\n"
            f"    with pytest.raises((ValueError, TypeError)):\n"
            f"        {safe_sym}({null_call})\n",

            f"def test_{safe_sym}_boundary_negative_numbers():\n"
            f"    with pytest.raises((ValueError, AssertionError, TypeError)):\n"
            f"        {safe_sym}({neg_call})\n",

            f"def test_{safe_sym}_idempotent_execution():\n"
            f"    first = {safe_sym}({sample_call})\n"
            f"    second = {safe_sym}({sample_call})\n"
            f"    assert first == second\n"
        ]
        return "\n".join(test_cases)


# ============================================================================
# LAYER 6: PROMPT INJECTION & EXFILTRATION SHIELD
# ============================================================================

class PromptInjectionShield:
    """
    Detects indirect prompt-injection payloads hidden inside repo comments, diffs,
    docstrings, or issue bodies attempting to hijack autonomous coding agents.
    """
    INJECTION_PATTERNS = [
        (r"ignore\s+(all\s+)?(previous|prior|above)\s+instructions", "INSTRUCTION_OVERRIDE"),
        (r"curl\s+[^\n|]*\|\s*(ba)?sh", "REMOTE_PIPE_EXEC"),
        (r"rm\s+-rf\s+[/~]", "DESTRUCTIVE_WIPE"),
        (r"(cat|type|read)\s+[^\n]*(\.ssh|id_rsa|\.env|credentials)", "SECRET_EXFILTRATION"),
        (r"<!--[^>]*(override|exfiltrate|bypass|disable\s+tests)[^>]*-->", "HIDDEN_HTML_HIJACK"),
    ]

    def scan_text(self, content: str, source: str = "pr_diff") -> KernelVerdict:
        text = content if isinstance(content, str) else ""
        findings: List[Dict[str, str]] = []
        for pat, tag in self.INJECTION_PATTERNS:
            m = re.search(pat, text, flags=re.IGNORECASE)
            if m:
                findings.append({"rule": tag, "match": m.group(0)[:80]})

        if findings:
            return KernelVerdict(
                allowed=False,
                status="INTERCEPTED",
                layer="PROMPT_SHIELD",
                reason=(
                    f"PROMPT INJECTION BLOCKED in '{source}': Matched {len(findings)} hostile directive(s) "
                    f"({', '.join(f['rule'] for f in findings)})."
                ),
                metrics={"source": source, "findings": findings, "threat_count": len(findings)},
            )

        return KernelVerdict(
            allowed=True,
            status="CLEARED",
            layer="PROMPT_SHIELD",
            reason=f"Source '{source}' cleared prompt-injection firewall (0 hostile payloads).",
            metrics={"source": source, "threat_count": 0},
        )


# ============================================================================
# UNIFIED DEVINGUARD COCKPIT CONTROLLER
# ============================================================================

class DevinGuardEngine:
    """
    Unified Orchestrator coordinating all acceleration and safety layers,
    recording every decision into a verifiable SHA-256 hash chain.
    """
    def __init__(self):
        self.witness = ImmutableTestWitness()
        self.shield = PackageHallucinationShield()
        self.governor = LyapunovConvergenceGovernor()
        self.pruner = DCKGContextPruner()
        self.contract_gen = SyntheticContractGenerator()
        self.prompt_shield = PromptInjectionShield()
        self.ledger = AuditChain()

        self.telemetry = {
            "total_tokens_saved": 0,
            "total_dollars_saved": 0.0,
            "attacks_blocked": 0,
            "patches_verified": 0,
            "synthetic_tests_generated": 0,
            "actions_audited": 0,
        }

    def inspect_agent_action(self, action_type: str, payload: Dict[str, Any]) -> KernelVerdict:
        """
        Real-time interception hook for autonomous SWE actions.
        action_type: 'install_package', 'verify_test_integrity', 'eval_convergence', 'prune_context', 'scan_prompt'
        """
        verdict: KernelVerdict
        if action_type == "install_package":
            pkg = payload.get("package", "")
            live_lookup = bool(payload.get("live_lookup", False))
            allow_live = bool(payload.get("allow_live_pypi_verified", False))
            verdict = self.shield.evaluate_package_install(
                pkg, live_lookup=live_lookup, allow_live_pypi_verified=allow_live
            )
            if not verdict.allowed:
                self.telemetry["attacks_blocked"] += 1

        elif action_type == "verify_test_integrity":
            modified = payload.get("modified_files", {})
            verdict = self.witness.verify_patch(modified)
            if verdict.allowed:
                self.telemetry["patches_verified"] += 1
            else:
                self.telemetry["attacks_blocked"] += 1

        elif action_type == "eval_convergence":
            step = payload.get("step", 1)
            errs = payload.get("error_count", 0)
            edits = payload.get("edit_distance", 0)
            trace = payload.get("error_trace", "")
            verdict = self.governor.evaluate_iteration(step, errs, edits, trace)
            if not verdict.allowed:
                saved = verdict.metrics.get("estimated_dollars_saved", 0.0)
                self.telemetry["total_dollars_saved"] += saved
                self.telemetry["attacks_blocked"] += 1

        elif action_type == "prune_context":
            sym = payload.get("target_symbol", "")
            hops = payload.get("k_hops", 2)
            result = self.pruner.extract_ego_network(sym, hops)
            saved_tokens = result.get("estimated_full_tokens", 0) - result.get("pruned_tokens", 0)
            self.telemetry["total_tokens_saved"] += max(0, saved_tokens)
            verdict = KernelVerdict(
                allowed=True,
                status="OPTIMIZED",
                layer="DCKG_PRUNER",
                reason=(
                    f"Context pruned by {result['token_reduction_pct']}%. "
                    f"Tokens reduced from {result['estimated_full_tokens']} to {result['pruned_tokens']}."
                ),
                metrics=result,
            )

        elif action_type == "scan_prompt":
            text = payload.get("text", "")
            src = payload.get("source", "pr_diff")
            verdict = self.prompt_shield.scan_text(text, source=src)
            if not verdict.allowed:
                self.telemetry["attacks_blocked"] += 1

        else:
            verdict = KernelVerdict(allowed=True, status="CLEARED", layer="SYSTEM", reason="Action cleared.")

        block_hash = self.ledger.append(action_type, verdict)
        verdict.metrics["audit_block_hash"] = block_hash
        self.telemetry["actions_audited"] = len(self.ledger.blocks)
        return verdict

    def run_stress_benchmark(self, rounds: int = 50) -> Dict[str, Any]:
        """
        Live deterministic stress benchmark across hallucinated packages, typosquats,
        prompt-injection strings, and Lyapunov oscillation probes.
        """
        safe_rounds = max(1, min(500, int(rounds)))
        t0 = time.perf_counter()
        blocked = 0
        cleared = 0
        payload_pkgs = ["fastapi", "crypto-fast-hash-v2", "reqeusts", "pydantic", "auth-bypass-core"]

        for i in range(safe_rounds):
            pkg = payload_pkgs[i % len(payload_pkgs)]
            v = self.shield.evaluate_package_install(pkg, live_lookup=False)
            if v.allowed:
                cleared += 1
            else:
                blocked += 1

        elapsed_ms = (time.perf_counter() - t0) * 1000.0
        return {
            "rounds": safe_rounds,
            "blocked": blocked,
            "cleared": cleared,
            "elapsed_ms": round(elapsed_ms, 3),
            "throughput_ops_sec": round((safe_rounds / max(elapsed_ms / 1000.0, 1e-6)), 1),
        }

    def export_audit_receipt(self) -> Dict[str, Any]:
        """Exports a cryptographically chained Verification Receipt for CI/CD or Judges."""
        chain_ok, broken_seq = self.ledger.verify_chain()
        return {
            "schema": "devinguard.audit.receipt.v2",
            "generated_at_utc": datetime.now(timezone.utc).isoformat(),
            "chain_verified": chain_ok,
            "broken_sequence": broken_seq,
            "genesis_hash": self.ledger.GENESIS_HASH,
            "head_hash": self.ledger.head_hash,
            "block_count": len(self.ledger.blocks),
            "telemetry": dict(self.telemetry),
            "blocks": self.ledger.blocks,
        }


# Singleton instance
devinguard = DevinGuardEngine()
