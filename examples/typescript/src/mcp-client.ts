/**
 * Stateless Streamable HTTP MCP client for x402.opendata.best/mcp.
 *
 * Demonstrates:
 * 1. Free discovery via `server/discover` (MCP 2026-07-28) and `initialize` / `tools/list` (MCP 2025-06-18)
 * 2. Site-scoped MCP endpoints (`/s/github-com/mcp`) to keep agent context windows small
 * 3. Inspecting an unpaid `tools/call` x402 v2 payment quote (HTTP 200 with `isError: true`)
 */

const BASE_URL = (process.env.OPENDATA_X402_BASE_URL ?? "https://x402.opendata.best").replace(/\/+$/, "");

interface JsonRpcResponse<T = Record<string, unknown>> {
  jsonrpc: string;
  id: number | string | null;
  result?: T;
  error?: { code: number; message: string; data?: unknown };
}

async function mcpRpc<T = Record<string, unknown>>(
  endpointUrl: string,
  method: string,
  params: Record<string, unknown> = {},
  id = 1,
): Promise<T> {
  const resp = await fetch(endpointUrl, {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
      Accept: "application/json, text/event-stream",
      "Mcp-Protocol-Version": "2026-07-28",
      "Mcp-Method": method,
    },
    body: JSON.stringify({ jsonrpc: "2.0", id, method, params }),
  });

  if (!resp.ok) {
    throw new Error(`MCP HTTP error ${resp.status} for ${method}`);
  }
  const payload = (await resp.json()) as JsonRpcResponse<T>;
  if (payload.error) {
    throw new Error(`MCP JSON-RPC error ${payload.error.code}: ${payload.error.message}`);
  }
  if (!payload.result) {
    throw new Error(`MCP response missing result for ${method}`);
  }
  return payload.result;
}

async function main(): Promise<void> {
  const site = process.argv[2] ?? "github-com";
  const scopedUrl = `${BASE_URL}/s/${site}/mcp`;

  console.log(`1) Discovering site-scoped MCP endpoint: ${scopedUrl}`);
  const discovered = await mcpRpc<{
    protocolVersion: string;
    serverInfo: { name: string; version: string };
    payment?: { protocol: string; version: number; network: string; schemes: string[] };
    tools: Array<{ name: string; title?: string; description?: string }>;
  }>(scopedUrl, "server/discover", {}, 1);

  console.log(
    `   server=${discovered.serverInfo.name}@${discovered.serverInfo.version} protocol=${discovered.protocolVersion} tools=${discovered.tools.length}`,
  );
  if (discovered.payment) {
    console.log(
      `   payment=${discovered.payment.protocol} v${discovered.payment.version} network=${discovered.payment.network} schemes=${discovered.payment.schemes.join(",")}`,
    );
  }
  for (const tool of discovered.tools) {
    console.log(`   - ${tool.name}: ${tool.title ?? ""}`);
  }

  const firstTool = discovered.tools[0]?.name;
  if (!firstTool) {
    throw new Error(`No tools returned from ${scopedUrl}`);
  }

  console.log(`\n2) Calling ${firstTool} without payment (free quote inspection)...`);
  const quoteResult = await mcpRpc<{
    isError?: boolean;
    structuredContent?: {
      x402Version?: number;
      error?: string;
      accepts?: Array<{ scheme: string; network: string; amount: string; payTo: string }>;
    };
  }>(
    scopedUrl,
    "tools/call",
    {
      name: firstTool,
      arguments:
        firstTool === "github_com__search"
          ? { searchType: "repositories", query: "x402 mcp", maxResults: 3 }
          : { maxResults: 3 },
    },
    2,
  );

  console.log(`   isError=${String(quoteResult.isError)} x402Version=${String(quoteResult.structuredContent?.x402Version)}`);
  for (const accept of quoteResult.structuredContent?.accepts ?? []) {
    const usd = (Number(accept.amount) / 1_000_000).toFixed(6);
    console.log(`   quote: scheme=${accept.scheme} network=${accept.network} max=$${usd} USDC payTo=${accept.payTo}`);
  }
  console.log("\nTo execute a paid MCP call, attach a signed x402 payload in params._meta[\"x402/payment\"].");
}

main().catch((err) => {
  console.error(err);
  process.exit(1);
});
