/**
 * Zero-cost discovery & HTTP 402 quote probe for x402.opendata.best.
 * No wallet or private key required.
 */

const BASE_URL = (process.env.OPENDATA_X402_BASE_URL ?? "https://x402.opendata.best").replace(/\/+$/, "");

interface PaymentRequirement {
  scheme: string;
  network: string;
  asset: string;
  amount: string;
  payTo: string;
  maxTimeoutSeconds?: number;
  extra?: Record<string, unknown>;
}

interface PaymentRequiredPayload {
  x402Version: number;
  error?: string;
  resource?: Record<string, unknown>;
  accepts: PaymentRequirement[];
  extensions?: {
    bazaar?: {
      info?: {
        input?: { body?: Record<string, unknown> };
        output?: { example?: Record<string, unknown> };
      };
    };
  };
}

function formatUsdc(atomicAmount: string): string {
  const micro = Number(atomicAmount);
  if (!Number.isFinite(micro)) return atomicAmount;
  return `$${(micro / 1_000_000).toFixed(6)} USDC`;
}

export async function probeEndpoint(
  site: string,
  endpoint: string,
  body: Record<string, unknown>,
): Promise<PaymentRequiredPayload> {
  const healthUrl = `${BASE_URL}/s/${site}/v1/health`;
  const healthResp = await fetch(healthUrl);
  if (!healthResp.ok) {
    throw new Error(`Health check failed for ${site}: HTTP ${healthResp.status}`);
  }
  const health = (await healthResp.json()) as Record<string, unknown>;
  console.log(`[health] ${site}: status=${String(health.status)} endpoints=${JSON.stringify(health.endpoints)}`);

  const url = `${BASE_URL}/s/${site}/v1/${endpoint}`;
  const resp = await fetch(url, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(body),
  });

  if (resp.status !== 402) {
    throw new Error(`Expected HTTP 402 quote from ${url}, got HTTP ${resp.status}`);
  }

  const header = resp.headers.get("payment-required");
  if (!header) {
    throw new Error(`Missing PAYMENT-REQUIRED header on HTTP 402 response from ${url}`);
  }

  const decoded = JSON.parse(Buffer.from(header, "base64").toString("utf8")) as PaymentRequiredPayload;
  console.log(`\n[quote] POST ${url}`);
  console.log(`  x402Version : ${decoded.x402Version}`);
  for (const accept of decoded.accepts) {
    console.log(
      `  scheme=${accept.scheme.padEnd(5)} network=${accept.network} maxAmount=${formatUsdc(accept.amount)} payTo=${accept.payTo}`,
    );
  }
  const sampleBody = decoded.extensions?.bazaar?.info?.input?.body;
  if (sampleBody) {
    console.log(`  bazaarInput : ${JSON.stringify(sampleBody)}`);
  }
  return decoded;
}

async function main(): Promise<void> {
  const site = process.argv[2] ?? "github-com";
  const endpoint = process.argv[3] ?? "search";
  const body = site === "github-com"
    ? { searchType: "repositories", query: "x402 mcp", maxResults: 3 }
    : { maxResults: 3 };

  await probeEndpoint(site, endpoint, body);
}

const isDirectRun = process.argv[1]?.endsWith("probe.ts") || process.argv[1]?.endsWith("probe.js");
if (isDirectRun) {
  main().catch((err) => {
    console.error(err);
    process.exit(1);
  });
}
