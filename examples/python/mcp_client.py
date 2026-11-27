"""Stateless Streamable HTTP MCP client for x402.opendata.best.

Demonstrates zero-cost `server/discover` and `tools/call` quote inspection on
site-scoped (`/s/{site}/mcp`) or full (`/mcp`) endpoints.
"""

from __future__ import annotations

import argparse
import json
import os
import urllib.request
from typing import Any

DEFAULT_BASE_URL = os.getenv("OPENDATA_X402_BASE_URL", "https://x402.opendata.best").rstrip("/")


def mcp_rpc(
    endpoint_url: str,
    method: str,
    params: dict[str, Any] | None = None,
    *,
    req_id: int = 1,
    timeout: float = 20.0,
) -> dict[str, Any]:
    req = urllib.request.Request(
        endpoint_url,
        data=json.dumps({"jsonrpc": "2.0", "id": req_id, "method": method, "params": params or {}}).encode("utf-8"),
        headers={
            "Content-Type": "application/json",
            "Accept": "application/json, text/event-stream",
            "Mcp-Protocol-Version": "2026-07-28",
            "Mcp-Method": method,
        },
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    if "error" in data:
        raise RuntimeError(f"MCP RPC error: {data['error']}")
    return data["result"]


def main() -> None:
    parser = argparse.ArgumentParser(description="Inspect x402.opendata.best MCP tools and payment quotes.")
    parser.add_argument("--site", default="github-com", help="Site slug for /s/{site}/mcp (empty for full /mcp)")
    args = parser.parse_args()

    url = f"{DEFAULT_BASE_URL}/s/{args.site}/mcp" if args.site else f"{DEFAULT_BASE_URL}/mcp"
    discovered = mcp_rpc(url, "server/discover", req_id=1)
    tools = discovered.get("tools", [])
    print(f"Endpoint : {url}")
    print(f"Server   : {discovered['serverInfo']['name']} v{discovered['serverInfo']['version']}")
    print(f"Protocol : {discovered.get('protocolVersion')}")
    print(f"Payment  : {json.dumps(discovered.get('payment'))}")
    print(f"Tools    : {len(tools)}")
    for t in tools[:5]:
        print(f"  - {t['name']}: {t.get('title', '')}")

    if tools:
        first = tools[0]["name"]
        call_args = (
            {"searchType": "repositories", "query": "x402 mcp", "maxResults": 3}
            if first == "github_com__search"
            else {"maxResults": 3}
        )
        quote = mcp_rpc(url, "tools/call", {"name": first, "arguments": call_args}, req_id=2)
        sc = quote.get("structuredContent") or {}
        print(f"\nUnpaid tools/call({first}) -> isError={quote.get('isError')}, x402Version={sc.get('x402Version')}")
        for accept in sc.get("accepts", []):
            usd = int(accept["amount"]) / 1_000_000
            print(f"  scheme={accept['scheme']:5s} network={accept['network']} max=${usd:.6f} USDC")


if __name__ == "__main__":
    main()
