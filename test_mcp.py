"""Unit tests for DevinGuard's zero-dependency JSON-RPC 2.0 MCP Server."""

import json
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from devinguard_mcp import DevinGuardMCPServer


class TestDevinGuardMCP(unittest.TestCase):

    def setUp(self):
        self.mcp = DevinGuardMCPServer()

    def test_mcp_initialize_and_tools_list(self):
        init_resp = self.mcp.handle_request({"jsonrpc": "2.0", "id": 1, "method": "initialize"})
        self.assertEqual(init_resp["result"]["serverInfo"]["name"], "devinguard-mcp")

        list_resp = self.mcp.handle_request({"jsonrpc": "2.0", "id": 2, "method": "tools/list"})
        tool_names = [t["name"] for t in list_resp["result"]["tools"]]
        self.assertIn("devinguard_inspect_package", tool_names)
        self.assertIn("devinguard_scan_prompt", tool_names)
        self.assertIn("devinguard_export_receipt", tool_names)

    def test_mcp_tool_calls_chain_into_audit_receipt(self):
        pkg_resp = self.mcp.handle_request({
            "jsonrpc": "2.0",
            "id": 3,
            "method": "tools/call",
            "params": {"name": "devinguard_inspect_package", "arguments": {"package": "reqeusts"}},
        })
        verdict = json.loads(pkg_resp["result"]["content"][0]["text"])
        self.assertFalse(verdict["allowed"])
        self.assertEqual(verdict["status"], "INTERCEPTED")

        receipt_resp = self.mcp.handle_request({
            "jsonrpc": "2.0",
            "id": 4,
            "method": "tools/call",
            "params": {"name": "devinguard_export_receipt", "arguments": {}},
        })
        receipt = json.loads(receipt_resp["result"]["content"][0]["text"])
        self.assertTrue(receipt["chain_verified"])
        self.assertEqual(receipt["block_count"], 1)


if __name__ == "__main__":
    unittest.main()
