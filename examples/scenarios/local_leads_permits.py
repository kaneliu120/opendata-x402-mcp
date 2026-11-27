"""Scenario 3: Local B2B Leads & Municipal Permits Pipeline.

Cross-references official US municipal permits with local businesses:
  1. us-permits-licenses/search  ($0.002/row) -> recent building permits & contractor licenses by ZIP
  2. google-maps-scraper/search  ($0.003/row) -> local contractors, addresses, ratings & phones

Default runs in --dry-run mode (free HTTP 402 quote + health check).
Pass --execute with EVM_PRIVATE_KEY funded with Base USDC to run live paid queries.
"""

from __future__ import annotations

import argparse
import asyncio
import json
import os
import sys
from pathlib import Path
from typing import Any

PYTHON_EXAMPLES_DIR = Path(__file__).resolve().parent.parent / "python"
if str(PYTHON_EXAMPLES_DIR) not in sys.path:
    sys.path.insert(0, str(PYTHON_EXAMPLES_DIR))

from probe import DEFAULT_BASE_URL, format_usdc, probe_endpoint  # noqa: E402
from quickstart import run_paid_request  # noqa: E402


def build_plan(zip_code: str, local_query: str, max_results: int) -> list[dict[str, Any]]:
    return [
        {
            "name": "US Building Permits",
            "site": "us-permits-licenses",
            "endpoint": "search",
            "body": {
                "zipCodes": [zip_code],
                "sortBy": "newest",
                "includeRawFields": False,
                "maxResults": max_results,
            },
        },
        {
            "name": "Google Maps Businesses",
            "site": "google-maps-scraper",
            "endpoint": "search",
            "body": {
                "searchQuery": local_query,
                "maxResults": max_results,
            },
        },
    ]


async def execute_plan(
    plan: list[dict[str, Any]],
    *,
    base_url: str,
    private_key: str,
    max_usd: str,
) -> list[dict[str, Any]]:
    results: list[dict[str, Any]] = []
    for step in plan:
        url = f"{base_url}/s/{step['site']}/v1/{step['endpoint']}"
        res = await run_paid_request(url, step["body"], private_key, max_usd=max_usd)
        rows = (res.get("body") or {}).get("rows", [])
        results.append({"source": step["name"], "status": res["status"], "rowCount": len(rows), "rows": rows})
    return results


def main() -> None:
    parser = argparse.ArgumentParser(description="Combine US building permits with local Google Maps business leads.")
    parser.add_argument("--zip", default="78701", help="US ZIP code for permits (default: 78701, Austin TX)")
    parser.add_argument("--local-query", default="general contractor in Austin TX", help="Google Maps search query")
    parser.add_argument("--max-results", type=int, default=3, help="Max rows per source (default: 3)")
    parser.add_argument("--execute", action="store_true", help="Run paid x402 calls (requires EVM_PRIVATE_KEY)")
    args = parser.parse_args()

    base_url = os.getenv("OPENDATA_X402_BASE_URL", DEFAULT_BASE_URL).rstrip("/")
    plan = build_plan(args.zip, args.local_query, args.max_results)

    if not args.execute:
        print(f"[dry-run] Estimating Local Leads Pipeline for ZIP={args.zip} (maxResults={args.max_results})...")
        total_micro = 0
        for step in plan:
            res = probe_endpoint(step["site"], step["endpoint"], step["body"], base_url=base_url)
            accept = res["quote"]["accepts"][0]
            total_micro += int(accept["amount"])
            print(
                f"  - {step['name']:22s} ({step['site']}/{step['endpoint']}): "
                f"scheme={accept['scheme']} max={format_usdc(accept['amount'])}"
            )
        print(f"Estimated ceiling across {len(plan)} sources: {format_usdc(total_micro)} (0-row/errors never charged)")
        return

    private_key = os.getenv("EVM_PRIVATE_KEY", "").strip()
    if not private_key:
        print("Missing EVM_PRIVATE_KEY for --execute mode.", file=sys.stderr)
        sys.exit(1)

    max_usd = os.getenv("MAX_USD_PER_PAYMENT", "$0.10")
    report = asyncio.run(execute_plan(plan, base_url=base_url, private_key=private_key, max_usd=max_usd))
    print(json.dumps({"zip": args.zip, "localQuery": args.local_query, "sources": report}, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
