"""
DevinGuard AI — Zero-Dependency Model Context Protocol (MCP) Stdio Server
=========================================================================
Exposes DevinGuard's fail-closed governance tools over JSON-RPC 2.0 stdio
so AI coding clients (Claude Code, Cursor, Devin, Codex) can invoke runtime
verification before installing packages, ingesting diffs, or committing fixes.
"""

from __future__ import annotations

import json
import os
import sys
from typing import Any, Dict, List, Optional

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from devinguard_engine import DevinGuardEngine


TOOLS: List[Dict[str, Any]] = [
    {
        "name": "devinguard_inspect_package",
        "description": "Checks a Python package against enterprise allowlist, Levenshtein typosquat distance, and optional live PyPI JSON API.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "package": {"type": "string"},
                "live_lookup": {"type": "boolean", "default": False},
            },
            "required": ["package"],
        },
    },
    {
        "name": "devinguard_scan_prompt",
        "description": "Scans code diffs or comments for indirect prompt-injection instructions and shell exfiltration.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "text": {"type": "string"},
                "source": {"type": "string", "default": "mcp_diff"},
            },
            "required": ["text"],
        },
    },
    {
        "name": "devinguard_eval_convergence",
        "description": "Evaluates Lyapunov iteration stability and aborts non-converging compile/test loops.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "step": {"type": "integer"},
                "error_count": {"type": "integer"},
                "edit_distance": {"type": "integer"},
                "error_trace": {"type": "string", "default": ""},
            },
            "required": ["step", "error_count", "edit_distance"],
        },
    },
    {
        "name": "devinguard_export_receipt",
        "description": "Exports the chained SHA-256 Audit Ledger receipt with verification proof.",
        "inputSchema": {"type": "object", "properties": {}},
    },
]


class DevinGuardMCPServer:
    def __init__(self, engine: Optional[DevinGuardEngine] = None):
        self.engine = engine or DevinGuardEngine()

    def handle_request(self, req: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        req_id = req.get("id")
        method = req.get("method", "")
        params = req.get("params") or {}

        if method == "notifications/initialized":
            return None

        if method == "initialize":
            return {
                "jsonrpc": "2.0",
                "id": req_id,
                "result": {
                    "protocolVersion": "2024-11-05",
                    "serverInfo": {"name": "devinguard-mcp", "version": "2.0.0"},
                    "capabilities": {"tools": {}},
                },
            }

        if method == "tools/list":
            return {"jsonrpc": "2.0", "id": req_id, "result": {"tools": TOOLS}}

        if method == "tools/call":
            name = params.get("name", "")
            args = params.get("arguments") or {}
            payload = self._dispatch_tool(name, args)
            return {
                "jsonrpc": "2.0",
                "id": req_id,
                "result": {
                    "content": [{"type": "text", "text": json.dumps(payload, indent=2)}],
                    "isError": bool(payload.get("error")),
                },
            }

        return {
            "jsonrpc": "2.0",
            "id": req_id,
            "error": {"code": -32601, "message": f"Method not found: {method}"},
        }

    def _dispatch_tool(self, name: str, args: Dict[str, Any]) -> Dict[str, Any]:
        if name == "devinguard_inspect_package":
            v = self.engine.inspect_agent_action("install_package", {
                "package": args.get("package", ""),
                "live_lookup": bool(args.get("live_lookup", False)),
            })
            return v.to_dict()

        if name == "devinguard_scan_prompt":
            v = self.engine.inspect_agent_action("scan_prompt", {
                "text": args.get("text", ""),
                "source": args.get("source", "mcp_diff"),
            })
            return v.to_dict()

        if name == "devinguard_eval_convergence":
            v = self.engine.inspect_agent_action("eval_convergence", {
                "step": args.get("step", 1),
                "error_count": args.get("error_count", 0),
                "edit_distance": args.get("edit_distance", 0),
                "error_trace": args.get("error_trace", ""),
            })
            return v.to_dict()

        if name == "devinguard_export_receipt":
            return self.engine.export_audit_receipt()

        return {"error": f"Unknown tool: {name}"}

    def serve_stdio(self):
        for raw_line in sys.stdin:
            line = raw_line.strip()
            if not line:
                continue
            try:
                req = json.loads(line)
            except json.JSONDecodeError as exc:
                resp = {"jsonrpc": "2.0", "id": None, "error": {"code": -32700, "message": str(exc)}}
                sys.stdout.write(json.dumps(resp) + "\n")
                sys.stdout.flush()
                continue
            resp = self.handle_request(req)
            if resp is not None:
                sys.stdout.write(json.dumps(resp) + "\n")
                sys.stdout.flush()


if __name__ == "__main__":
    DevinGuardMCPServer().serve_stdio()
