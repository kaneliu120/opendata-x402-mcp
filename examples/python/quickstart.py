"""Minimal Python x402 v2 client for x402.opendata.best using x402[httpx].

Supports both:
- `upto` (Permit2, billed only for rows actually delivered)
- `exact` (EIP-3009 fixed quote)

Free quote check:
  python3 quickstart.py --dry-run

Paid request (requires EVM_PRIVATE_KEY funded with Base USDC):
  EVM_PRIVATE_KEY=0x... python3 quickstart.py
"""

from __future__ import annotations

import argparse
import asyncio
import json
import os
import sys
from typing import Any

from probe import DEFAULT_BASE_URL, format_usdc, probe_endpoint


async def run_paid_request(
    url: str,
    payload: dict[str, Any],
    private_key: str,
    max_usd: str = "$0.10",
) -> dict[str, Any]:
    from eth_account import Account
    from x402 import x402Client
    from x402.http import x402HTTPClient
    from x402.http.clients import x402HttpxClient
    from x402.mechanisms.evm import EthAccountSigner
    from x402.mechanisms.evm.exact import ExactEvmClientScheme
    from x402.mechanisms.evm.upto import UptoEvmClientScheme

    account = Account.from_key(private_key)
    signer = EthAccountSigner(account)

    client = x402Client().set_spend_controls({"max_amount_per_payment": max_usd})
    # Register upto (per-delivered-row via Permit2) and exact (EIP-3009)
    client.register("eip155:*", UptoEvmClientScheme(signer))
    client.register("eip155:*", ExactEvmClientScheme(signer))

    http_helper = x402HTTPClient(client)
    async with x402HttpxClient(client, timeout=60.0) as http:
        response = await http.post(url, json=payload)
        await response.aread()
        receipt = None
        if response.is_success:
            try:
                settle = http_helper.get_payment_settle_response(lambda name: response.headers.get(name))
                receipt = settle.model_dump(by_alias=True, exclude_none=True)
            except ValueError:
                receipt = None
        return {
            "status": response.status_code,
            "payer": account.address,
            "receipt": receipt,
            "body": response.json() if response.content else None,
        }


def main() -> None:
    try:
        from dotenv import load_dotenv

        load_dotenv()
    except ImportError:
        pass

    parser = argparse.ArgumentParser(description="Call x402.opendata.best with automatic x402 v2 payment.")
    parser.add_argument("--dry-run", action="store_true", help="Fetch HTTP 402 quote only (free, no wallet needed)")
    parser.add_argument("--site", default="github-com")
    parser.add_argument("--endpoint", default="search")
    parser.add_argument("--query", default="x402 mcp")
    parser.add_argument("--max-results", type=int, default=3)
    args = parser.parse_args()

    base_url = os.getenv("OPENDATA_X402_BASE_URL", DEFAULT_BASE_URL).rstrip("/")
    max_usd = os.getenv("MAX_USD_PER_PAYMENT", "$0.10")
    payload = {"searchType": "repositories", "query": args.query, "maxResults": args.max_results}

    if args.dry_run:
        print("Running in --dry-run mode (no wallet signing, zero USDC spent).")
        res = probe_endpoint(args.site, args.endpoint, payload, base_url=base_url)
        for accept in res["quote"]["accepts"]:
            print(
                f"  scheme={accept['scheme']:5s} network={accept['network']} "
                f"max={format_usdc(accept['amount'])}"
            )
        return

    private_key = os.getenv("EVM_PRIVATE_KEY", "").strip()
    if not private_key:
        print("Missing EVM_PRIVATE_KEY. Use --dry-run for a free quote probe.", file=sys.stderr)
        sys.exit(1)

    url = f"{base_url}/s/{args.site}/v1/{args.endpoint}"
    result = asyncio.run(run_paid_request(url, payload, private_key, max_usd=max_usd))
    print(json.dumps(result, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
