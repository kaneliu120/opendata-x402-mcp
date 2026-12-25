# OpenData Shop — x402 v2 & Remote MCP Web Intelligence

[![OpenData Shop Web Intelligence (x402 USDC) MCP connector – tool definition quality and endpoint health on Glama](https://glama.ai/mcp/connectors/best.opendata.x402/web-intelligence/badges/score.svg)](https://glama.ai/mcp/connectors/best.opendata.x402/web-intelligence)
[![Protocol: x402 v2 (USDC on Base, Solana and more)](https://img.shields.io/badge/x402-v2%20USDC%20Base%20%7C%20Solana-0052FF.svg)](https://x402.opendata.best/.well-known/x402)
[![MCP: 2026-07-28 & 2025-06-18](https://img.shields.io/badge/MCP-Streamable%20HTTP-10B981.svg)](https://x402.opendata.best/mcp)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

Pay-per-delivered-row structured web intelligence for AI agents and developers over **HTTP (`x402 v2`, USDC on Base, Solana, Polygon, Arbitrum, Monad, World Chain and Incentiv; MPP also accepted)** and **Remote MCP (Stateless Streamable HTTP)**.

No accounts, no API keys, no monthly subscriptions, and **zero charge on empty results or errors**.

> **Superseded:** the current catalog, the per-directory MCP URLs and a tested payment example now live in [opendata-best-web-data-mcp](https://github.com/kaneliu120/opendata-best-web-data-mcp) ([How to pay](https://github.com/kaneliu120/opendata-best-web-data-mcp#how-to-pay)). The numbers and tables in this repository are an older snapshot.

- **OpenData Shop (catalog, samples, account)**: [https://shop.opendata.best](https://shop.opendata.best)
- **Gateway & Interactive Docs**: [https://x402.opendata.best](https://x402.opendata.best)
- **Current Catalog**: [opendata-best-web-data-mcp](https://github.com/kaneliu120/opendata-best-web-data-mcp#catalog) · older snapshot: [CATALOG.md](CATALOG.md)
- **Glama Verified Connector**: [best.opendata.x402/web-intelligence](https://glama.ai/mcp/connectors/best.opendata.x402/web-intelligence)
- **Machine-Readable Discovery**: [`/.well-known/x402`](https://x402.opendata.best/.well-known/x402) · [`/llms.txt`](https://x402.opendata.best/llms.txt) · [`/openapi.json`](https://x402.opendata.best/openapi.json)

---

## Why OpenData Shop x402 & MCP

| Feature | Details |
|---|---|
| **Pay-per-delivered-row (`upto`)** | Authorizes a maximum budget via Permit2 and settles **only for rows actually returned** (the USDC row price is quoted in the 402 response). Also supports fixed-quote `exact` (EIP-3009). |
| **Seven settlement networks plus MPP** | The same 402 quote offers USDC on Base, Polygon, Arbitrum, Monad, World Chain and Incentiv (EVM) and Solana mainnet. The live list is in [`/.well-known/x402`](https://x402.opendata.best/.well-known/x402). The HTTP API also accepts MPP (Machine Payments Protocol). |
| **Zero-risk error guarantee** | Empty results (`404 no_results`), invalid parameters (`422`), upstream errors (`502`), and timeouts (`504`) are **never charged** (`"charged": false`). |
| **Dual-generation Stateless MCP** | Supports both MCP `2026-07-28` (`server/discover`, `Mcp-Method` headers) and legacy `2025-06-18` (`initialize` / `tools/list`) with no sticky session required. |
| **Site-scoped MCP endpoints** | Connect the full gateway at `/mcp`, or scope to a single source at `/s/{slug}/mcp` (for example `/s/github-com/mcp`) to keep agent tool context small. |
| **Strict row schema** | One structured JSON entity per row (`rows[]`, `rowCount`, `rowsDelivered`, `rowsBilled`), backed by per-site OpenAPI 3.1 specs at `/s/{slug}/openapi.json`. |

---

## Public Data Catalog Overview (15 Categories)

Pricing is denominated in USDC and is the same on every supported network. The live tool list and [`/openapi.json`](https://x402.opendata.best/openapi.json) are authoritative for current sources and endpoints; see [opendata-best-web-data-mcp](https://github.com/kaneliu120/opendata-best-web-data-mcp#catalog). [CATALOG.md](CATALOG.md) is an older snapshot with exact REST paths, MCP tool names, and OpenAPI links.

| Category | Public Sources | Endpoints | Price / Row | Representative Sources |
|---|---:|---:|---|---|
| [Tools](CATALOG.md#tools) | 1 | 1 | `$0.0020` | `github-com` (repos, issues, PRs, code, users) |
| [AI / Machine Learning](CATALOG.md#artificial-intelligencemachine-learning) | 1 | 1 | `$0.0020` | `huggingface-co` (models, datasets, Spaces, papers) |
| [News, Media](CATALOG.md#news-media) | 1 | 3 | `$0.0020` | `hackernews-com` (feeds, items, keyword search) |
| [Finance](CATALOG.md#finance) | 1 | 3 | `$0.0020` | `polymarket-com` (events, markets, search) |
| [Mapping](CATALOG.md#mapping) | 1 | 1 | `$0.0030` | `google-maps-scraper` (US places, addresses, phones, ratings) |
| [Jobs](CATALOG.md#jobs) | 6 | 15 | `$0.0030` | `indeed-com`, `glassdoor-com`, `upwork-com`, `freelancer-com`, `seek-com`, `bayt-com` |
| [Business](CATALOG.md#business) | 12 | 18 | `$0.0030` | `yelp-com`, `thomasnet-com`, `europages-com`, `xometry-com`, `fiverr-com`, `angi-com` |
| [eCommerce](CATALOG.md#ecommerce) | 21 | 56 | `$0.0030` | `amazon-com`, `ebay-com`, `etsy-com`, `walmart-com`, `costco-com`, `alibaba-1688-com`, `faire-com`, `coupang-com`, `rakuten-com`, `shopee-com` |
| [Travel](CATALOG.md#travel) | 8 | 8 | `$0.0050` | `airbnb-com`, `booking-com`, `expedia-com`, `agoda-com`, `skyscanner-net`, `trip-com`, `tripadvisor-com` |
| [Food](CATALOG.md#food) | 9 | 22 | `$0.0030` | `doordash-com`, `ubereats-com`, `instacart-com`, `deliveroo-com`, `wolt-com`, `grab-com` |
| [Events](CATALOG.md#events) | 4 | 6 | `$0.0030` | `ticketmaster-com`, `stubhub-com`, `seatgeek-com`, `axs-com` |
| [Data & Real Estate](CATALOG.md#data) | 29 | 33 | `$0.0020–$0.0030` | `us-permits-licenses` (`$0.0020`), `zillow-com`, `realtor-com`, `rightmove-com`, `apps-apple-com`, `play-google-com` |
| [Movies](CATALOG.md#movies) | 1 | 1 | `$0.0030` | `imdb-com` |
| [Entertainment](CATALOG.md#entertainment) | 1 | 1 | `$0.0030` | `douban-com` |
| [Social](CATALOG.md#social) | 3 | 3 | `$0.0030` | `reddit-com`, `telegram-com`, `nextdoor-com` |

---

## Quickstart 1: Connect via MCP

Discovery methods (`server/discover`, `initialize`, `ping`, `tools/list`) are completely free. Ready-to-use config files live in [`configs/`](configs/).

### Recommended: Site-Scoped MCP (Small Context Window)

Connect only the data sources your agent needs ([`configs/site-scoped.mcp.json`](configs/site-scoped.mcp.json)):

```json
{
  "mcpServers": {
    "opendata-github": {
      "type": "http",
      "url": "https://x402.opendata.best/s/github-com/mcp"
    },
    "opendata-hackernews": {
      "type": "http",
      "url": "https://x402.opendata.best/s/hackernews-com/mcp"
    },
    "opendata-polymarket": {
      "type": "http",
      "url": "https://x402.opendata.best/s/polymarket-com/mcp"
    },
    "opendata-us-permits": {
      "type": "http",
      "url": "https://x402.opendata.best/s/us-permits-licenses/mcp"
    }
  }
}
```

### Full Gateway MCP (All Tools)

- **Cursor** (`.cursor/mcp.json`, see [`configs/cursor.mcp.json`](configs/cursor.mcp.json)):
  ```json
  {
    "mcpServers": {
      "opendata-best-x402": {
        "url": "https://x402.opendata.best/mcp"
      }
    }
  }
  ```
- **Claude Code** (`claude mcp add --transport http opendata-best-x402 https://x402.opendata.best/mcp` or [`configs/claude-code.mcp.json`](configs/claude-code.mcp.json))
- **VS Code** (`.vscode/mcp.json`, see [`configs/vscode.mcp.json`](configs/vscode.mcp.json))

### How Paid MCP Tool Calls Work (x402 MCP Transport v2)

Per the [x402 MCP v2 specification](https://docs.x402.org/guides/mcp-server-with-x402), `POST /mcp` always returns HTTP `200`:

1. An unpaid `tools/call` returns `isError: true` with the x402 payment quote inside `structuredContent` (and serialized in `content[0].text`).
2. An x402-capable MCP client signs the quote and retries the same `tools/call` with the signed payload in `params._meta["x402/payment"]`.
3. On success, the tool returns structured rows and attaches the on-chain settlement receipt in `result._meta["x402/payment-response"]`.

---

## Quickstart 2: TypeScript (`@x402/fetch`)

Full runnable project in [`examples/typescript/`](examples/typescript/).

```bash
cd examples/typescript
npm install

# 1) Free quote & health probe (no wallet required)
npm run probe

# 2) Free MCP discovery & unpaid quote inspection
npm run mcp

# 3) Paid x402 call (Base USDC wallet required, capped at $0.10 by default)
EVM_PRIVATE_KEY=0x... npm run quickstart
```

Minimal code snippet (`examples/typescript/src/quickstart.ts`):

```ts
import { x402Client } from "@x402/core/client";
import { ExactEvmScheme } from "@x402/evm/exact/client";
import { UptoEvmScheme } from "@x402/evm/upto/client";
import { wrapFetchWithPayment, x402HTTPClient } from "@x402/fetch";
import { privateKeyToAccount } from "viem/accounts";

const signer = privateKeyToAccount(process.env.EVM_PRIVATE_KEY as `0x${string}`);
const client = new x402Client();
client.setSpendControls({ maxAmountPerPayment: "$0.10" });
client.register("eip155:*", new UptoEvmScheme(signer));
client.register("eip155:*", new ExactEvmScheme(signer));

const fetchWithPayment = wrapFetchWithPayment(fetch, client);
const httpClient = new x402HTTPClient(client);

const response = await fetchWithPayment("https://x402.opendata.best/s/github-com/v1/search", {
  method: "POST",
  headers: { "Content-Type": "application/json" },
  body: JSON.stringify({ searchType: "repositories", query: "x402 mcp", maxResults: 3 }),
});
const result = await httpClient.processResponse(response);
console.log(result.paymentStatus, result.body);
```

---

## Quickstart 3: Python (`x402[httpx]`)

Full runnable examples in [`examples/python/`](examples/python/).

```bash
cd examples/python
pip install -r requirements.txt

# 1) Free quote & health probe (uses Python stdlib only — no pip install needed)
python3 probe.py --site github-com --endpoint search --max-results 3

# 2) Free MCP discovery & unpaid quote inspection (stdlib only)
python3 mcp_client.py --site github-com

# 3) Dry-run quote check or live paid x402 call
python3 quickstart.py --dry-run
EVM_PRIVATE_KEY=0x... python3 quickstart.py --query "x402 mcp" --max-results 3
```

---

## Request & Output Schema Examples

Every paid endpoint returns a uniform envelope containing `rows`, `rowCount`, `rowsDelivered`, `rowsBilled`, and `meta`.

### `POST /s/github-com/v1/search` (`$0.0020/row`)

Request:
```json
{
  "searchType": "repositories",
  "query": "stars:>50000",
  "maxResults": 3
}
```

Response shape:
```json
{
  "jobId": "job_github-c_example",
  "status": "succeeded",
  "done": true,
  "rowCount": 3,
  "rowsDelivered": 3,
  "rowsBilled": 3,
  "rows": [
    {
      "name": "...",
      "kind": "repository",
      "fullName": "owner/repo",
      "ownerLogin": "owner",
      "language": "TypeScript",
      "url": "https://github.com/owner/repo"
    }
  ],
  "meta": {
    "site": "github-com",
    "endpoint": "search",
    "maxResults": 3
  }
}
```

### `POST /s/polymarket-com/v1/search` (`$0.0020/row`)

Request:
```json
{ "query": "bitcoin", "maxResults": 3 }
```
Row fields include `recordType`, `title`, `slug`, `locale`, `volume24hr`, `liquidity`.

### `POST /s/us-permits-licenses/v1/search` (`$0.0020/row`)

Request:
```json
{ "zipCodes": ["78701"], "sortBy": "newest", "includeRawFields": false, "maxResults": 3 }
```
Row fields include `rowType`, `recordType`, `recordDate`, `status`, `permitType`, `licenseType`.

---

## Real-World Multi-Source Agent Scenarios

Three runnable end-to-end pipelines live in [`examples/scenarios/`](examples/scenarios/). Each defaults to **free `--dry-run` mode** (verifying live endpoint health and summing exact x402 ceiling quotes) and supports `--execute` with `EVM_PRIVATE_KEY`:

| Scenario | Script | Sources Combined | Ceiling @ 3 rows/source |
|---|---|---|---:|
| **1. AI & Open-Source Radar** | [`examples/scenarios/ai_research_radar.py`](examples/scenarios/ai_research_radar.py) | `github-com` + `hackernews-com` + `huggingface-co` | `$0.0180` |
| **2. Prediction Market & Tech Brief** | [`examples/scenarios/prediction_market_brief.py`](examples/scenarios/prediction_market_brief.py) | `polymarket-com` + `hackernews-com` | `$0.0120` |
| **3. Local B2B Leads & US Permits** | [`examples/scenarios/local_leads_permits.py`](examples/scenarios/local_leads_permits.py) | `us-permits-licenses` + `google-maps-scraper` | `$0.0150` |

```bash
# Free dry-run (health + live HTTP 402 quote check across all sources)
python3 examples/scenarios/ai_research_radar.py --topic "x402" --max-results 3
python3 examples/scenarios/prediction_market_brief.py --query "bitcoin" --max-results 3
python3 examples/scenarios/local_leads_permits.py --zip 78701 --max-results 3

# Live paid run (requires Base USDC wallet)
EVM_PRIVATE_KEY=0x... python3 examples/scenarios/ai_research_radar.py --topic "x402" --max-results 3 --execute
```

---

## HTTP Status Codes & Billing Guarantees

| HTTP Status | Meaning | Charged? |
|---|---|---|
| `200 OK` | Delivered `>= 1` rows | **Yes** (`upto`: actual delivered rows; `exact`: quoted amount, or nothing if the run stops early with fewer rows than quoted) |
| `402 Payment Required` | Missing/invalid payment header or settlement rejected | **No** (`"charged": false`) |
| `404 Not Found` (`no_results`) | Query succeeded but returned 0 rows | **No** (`"charged": false`) |
| `422 Unprocessable Entity` | Invalid input parameter | **No** (`"charged": false`) |
| `429 Too Many Requests` | Rate limit or unsettled cooldown triggered | **No** (`"charged": false`) |
| `502 Bad Gateway` | Upstream source unavailable or blocked | **No** (`"charged": false`) |
| `503 Service Unavailable` | Settlement confirmation pending (`Retry-After` set) | Retry with identical payment payload for idempotent reconciliation |
| `504 Gateway Timeout` | Collection exceeded wait budget and was cancelled | **No** (`"charged": false`) |

---

## Repository Layout

```
.
├── CATALOG.md                       # Full 99-source / 172-endpoint public catalog
├── glama.json                       # Glama MCP server maintainer metadata
├── configs/                         # Copy-paste configs for Cursor, Claude Code, VS Code, Site-Scoped MCP
├── examples/
│   ├── typescript/                  # @x402/fetch + @x402/evm quickstart, free quote probe, MCP client
│   ├── python/                      # x402[httpx] quickstart, stdlib quote probe, MCP client
│   └── scenarios/                   # 3 multi-source agent scripts (AI Radar, Market Brief, Permits+Leads)
└── tests/
    └── test_examples.py             # Config, compliance, unit & zero-cost live contract tests
```

---

## Links & Contact

- **Website**: [https://opendata.best](https://opendata.best)
- **x402 Gateway**: [https://x402.opendata.best](https://x402.opendata.best)
- **Glama Connector**: [https://glama.ai/mcp/connectors/best.opendata.x402/web-intelligence](https://glama.ai/mcp/connectors/best.opendata.x402/web-intelligence)
- **Privacy Policy**: [https://opendata.best/privacy](https://opendata.best/privacy)
- **Support / Maintainer**: `kane@opendata.best`

## License

MIT — see [LICENSE](LICENSE).
