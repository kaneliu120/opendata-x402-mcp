"""Zero-cost discovery & HTTP 402 quote probe for x402.opendata.best.

No wallet or private key required.
"""

from __future__ import annotations

import argparse
import base64
import json
import os
import urllib.error
import urllib.request
from typing import Any

DEFAULT_BASE_URL = os.getenv("OPENDATA_X402_BASE_URL", "https://x402.opendata.best").rstrip("/")


def format_usdc(atomic_amount: str | int) -> str:
    try:
        return f"${int(atomic_amount) / 1_000_000:.6f} USDC"
    except (TypeError, ValueError):
        return str(atomic_amount)


def decode_payment_required_header(header_value: str) -> dict[str, Any]:
    raw = base64.b64decode(header_value).decode("utf-8")
    data = json.loads(raw)
    if not isinstance(data, dict) or "accepts" not in data:
        raise ValueError("Decoded PAYMENT-REQUIRED header is missing 'accepts'")
    return data


def probe_endpoint(
    site: str,
    endpoint: str,
    body: dict[str, Any],
    *,
    base_url: str = DEFAULT_BASE_URL,
    timeout: float = 15.0,
) -> dict[str, Any]:
    health_url = f"{base_url}/s/{site}/v1/health"
    with urllib.request.urlopen(health_url, timeout=timeout) as resp:
        health = json.loads(resp.read().decode("utf-8"))
    if not health.get("ok"):
        raise RuntimeError(f"Unhealthy endpoint {health_url}: {health}")

    url = f"{base_url}/s/{site}/v1/{endpoint}"
    req = urllib.request.Request(
        url,
        data=json.dumps(body).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            raise RuntimeError(f"Expected HTTP 402 from {url}, got HTTP {resp.status}")
    except urllib.error.HTTPError as exc:
        if exc.code != 402:
            detail = exc.read().decode("utf-8", errors="replace")
            raise RuntimeError(f"Expected HTTP 402 from {url}, got HTTP {exc.code}: {detail[:300]}") from exc
        header = exc.headers.get("PAYMENT-REQUIRED") or exc.headers.get("payment-required")
        if not header:
            raise RuntimeError(f"HTTP 402 from {url} is missing PAYMENT-REQUIRED header") from exc
        quote = decode_payment_required_header(header)

    return {"health": health, "url": url, "quote": quote}


def main() -> None:
    parser = argparse.ArgumentParser(description="Probe an x402.opendata.best endpoint quote (free).")
    parser.add_argument("--site", default="github-com", help="Site slug (default: github-com)")
    parser.add_argument("--endpoint", default="search", help="Endpoint name (default: search)")
    parser.add_argument("--max-results", type=int, default=3, help="Requested row cap (default: 3)")
    args = parser.parse_args()

    body: dict[str, Any] = {"maxResults": args.max_results}
    if args.site == "github-com" and args.endpoint == "search":
        body.update({"searchType": "repositories", "query": "x402 mcp"})

    result = probe_endpoint(args.site, args.endpoint, body)
    health = result["health"]
    quote = result["quote"]

    print(f"[health] {args.site}: status={health.get('status')} endpoints={health.get('endpoints')}")
    print(f"[quote]  POST {result['url']} (x402 v{quote.get('x402Version')})")
    for accept in quote.get("accepts", []):
        print(
            f"  scheme={accept['scheme']:5s} network={accept['network']} "
            f"max={format_usdc(accept['amount'])} payTo={accept['payTo']}"
        )
    bazaar_input = quote.get("extensions", {}).get("bazaar", {}).get("info", {}).get("input", {}).get("body")
    if bazaar_input:
        print(f"  bazaarInput: {json.dumps(bazaar_input)}")


if __name__ == "__main__":
    main()
