"""Unit & live zero-cost contract tests for opendata-x402-mcp examples."""

from __future__ import annotations

import base64
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "examples" / "python"))
sys.path.insert(0, str(ROOT / "examples" / "scenarios"))

import ai_research_radar  # noqa: E402
import local_leads_permits  # noqa: E402
import mcp_client  # noqa: E402
import prediction_market_brief  # noqa: E402
import probe  # noqa: E402


REDLINE_SLUGS = {"linkedin-com", "facebook-com", "tiktok-com", "youtube-com", "bet365-com"}

# commercial_caution sites are approved for public listing alongside every other fleet site.
APPROVED_CAUTION_SLUGS = {
    "amazon-com",
    "ebay-com",
    "airbnb-com",
    "indeed-com",
    "glassdoor-com",
    "reddit-com",
    "telegram-com",
    "yelp-com",
    "nextdoor-com",
    "etsy-com",
}


def test_glama_and_mcp_configs_valid_json() -> None:
    glama = json.loads((ROOT / "glama.json").read_text(encoding="utf-8"))
    assert glama["$schema"] == "https://glama.ai/mcp/schemas/server.json"
    assert "kaneliu120" in glama["maintainers"]

    for name in ("cursor.mcp.json", "claude-code.mcp.json", "vscode.mcp.json", "site-scoped.mcp.json"):
        cfg = json.loads((ROOT / "configs" / name).read_text(encoding="utf-8"))
        assert isinstance(cfg, dict) and cfg


def test_public_docs_exclude_redline_and_list_approved_sites() -> None:
    for doc_name in ("README.md", "CATALOG.md"):
        text = (ROOT / doc_name).read_text(encoding="utf-8")
        for slug in REDLINE_SLUGS:
            assert slug not in text, f"Unexpected redline slug {slug!r} found in {doc_name}"
    catalog = (ROOT / "CATALOG.md").read_text(encoding="utf-8")
    for slug in APPROVED_CAUTION_SLUGS:
        assert f"`{slug}`" in catalog, f"Approved slug {slug!r} missing from CATALOG.md"


def test_docs_code_blocks_have_no_markdown_links() -> None:
    for doc_name in ("README.md", "CATALOG.md"):
        text = (ROOT / doc_name).read_text(encoding="utf-8")
        for block in re.findall(r"```[\s\S]*?```", text):
            assert not re.search(r"\[https?://[^\]]+\]\(https?://", block), (
                f"Markdown link found inside fenced code block in {doc_name}"
            )
        stripped = re.sub(r"```[\s\S]*?```", "", text)
        for inline in re.findall(r"`[^`]+`", stripped):
            assert not re.search(r"\[https?://[^\]]+\]\(https?://", inline), (
                f"Markdown link found inside inline code in {doc_name}: {inline}"
            )


def test_decode_payment_required_header() -> None:
    sample = {"x402Version": 2, "accepts": [{"scheme": "upto", "network": "eip155:8453", "amount": "6000"}]}
    encoded = base64.b64encode(json.dumps(sample).encode("utf-8")).decode("ascii")
    decoded = probe.decode_payment_required_header(encoded)
    assert decoded["x402Version"] == 2
    assert probe.format_usdc("6000") == "$0.006000 USDC"


def test_scenario_plans_well_formed() -> None:
    p1 = ai_research_radar.build_plan("x402", 3)
    assert [s["site"] for s in p1] == ["github-com", "hackernews-com", "huggingface-co"]

    p2 = prediction_market_brief.build_plan("bitcoin", 3)
    assert [s["site"] for s in p2] == ["polymarket-com", "hackernews-com"]

    p3 = local_leads_permits.build_plan("78701", "contractor in Austin TX", 3)
    assert [s["site"] for s in p3] == ["us-permits-licenses", "google-maps-scraper"]


def test_live_quote_probe_and_mcp_discovery() -> None:
    # Zero-cost read-only live checks against x402.opendata.best
    res = probe.probe_endpoint("github-com", "search", {"searchType": "repositories", "query": "x402", "maxResults": 3})
    assert res["health"]["ok"] is True
    assert res["quote"]["x402Version"] == 2
    schemes = {a["scheme"] for a in res["quote"]["accepts"]}
    assert {"upto", "exact"}.issubset(schemes)

    discovered = mcp_client.mcp_rpc("https://x402.opendata.best/s/github-com/mcp", "server/discover")
    assert discovered["serverInfo"]["name"] == "opendata-best-x402"
    assert any(t["name"] == "github_com__search" for t in discovered["tools"])
