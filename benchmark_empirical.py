"""
DevinGuard AI — Empirical Real-Dataset & Live PyPI Benchmark
===========================================================
Satisfies empirical validation on real Python standard library modules,
the DevinGuard repository itself, and live https://pypi.org JSON API calls.
"""

from __future__ import annotations

import os
import sys
import time
import inspect
import json
import argparse
import difflib
import email.parser
import http.client
import urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from devinguard_engine import DevinGuardEngine, PackageHallucinationShield


def load_real_corpus() -> dict[str, str]:
    repo_dir = os.path.dirname(os.path.abspath(__file__))
    files: dict[str, str] = {}

    for fname in ("devinguard_engine.py", "devinguard_mcp.py", "run_demo.py", "test_devinguard.py", "test_mcp.py"):
        fpath = os.path.join(repo_dir, fname)
        if os.path.exists(fpath):
            with open(fpath, "r", encoding="utf-8") as fh:
                files[f"devinguard/{fname}"] = fh.read()

    for mod_name, mod in [
        ("stdlib/json_init.py", json),
        ("stdlib/argparse.py", argparse),
        ("stdlib/difflib.py", difflib),
        ("stdlib/email_parser.py", email.parser),
        ("stdlib/http_client.py", http.client),
        ("stdlib/urllib_request.py", urllib.request),
    ]:
        try:
            files[mod_name] = inspect.getsource(mod)
        except OSError:
            pass
    return files


def run_empirical_benchmark():
    corpus = load_real_corpus()
    engine = DevinGuardEngine()

    t0 = time.perf_counter()
    engine.pruner.index_repository(corpus)
    index_ms = (time.perf_counter() - t0) * 1000.0

    verdict = engine.inspect_agent_action("prune_context", {
        "target_symbol": "DevinGuardEngine.inspect_agent_action",
        "k_hops": 1,
    })
    m = verdict.metrics

    shield = PackageHallucinationShield()
    live_probes = ["fastapi", "pydantic", "reqeusts", "devinguard-nonexistent-llm-pkg-404"]
    pkg_results = []
    for pkg in live_probes:
        v = shield.evaluate_package_install(pkg, live_lookup=True)
        pkg_results.append({
            "package": pkg,
            "allowed": v.allowed,
            "status": v.status,
            "tier": v.metrics.get("verification_tier"),
            "threat_type": v.metrics.get("threat_type"),
        })

    print(json.dumps({
        "real_files_indexed": len(corpus),
        "total_qualified_ast_symbols": m["total_repo_symbols"],
        "ast_index_ms": round(index_ms, 2),
        "target_symbol": m["target_symbol"],
        "estimated_full_tokens": m["estimated_full_tokens"],
        "pruned_tokens": m["pruned_tokens"],
        "token_reduction_pct": m["token_reduction_pct"],
        "included_symbol_count": m["symbol_count"],
        "package_live_probes": pkg_results,
    }, indent=2))


if __name__ == "__main__":
    run_empirical_benchmark()
