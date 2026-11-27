/**
 * Minimal x402 v2 paid request example for x402.opendata.best using @x402/fetch.
 *
 * Supports both:
 * - `upto` (Permit2, billed only for rows actually delivered)
 * - `exact` (EIP-3009 fixed quote)
 *
 * Run free quote check:
 *   npm run quickstart:dry-run
 *
 * Run real paid call (requires EVM_PRIVATE_KEY funded with Base USDC):
 *   EVM_PRIVATE_KEY=0x... npm run quickstart
 */

import "dotenv/config";
import { x402Client } from "@x402/core/client";
import { ExactEvmScheme } from "@x402/evm/exact/client";
import { UptoEvmScheme } from "@x402/evm/upto/client";
import { wrapFetchWithPayment, x402HTTPClient } from "@x402/fetch";
import { privateKeyToAccount } from "viem/accounts";
import { probeEndpoint } from "./probe.js";

const BASE_URL = (process.env.OPENDATA_X402_BASE_URL ?? "https://x402.opendata.best").replace(/\/+$/, "");
const MAX_USD_PER_PAYMENT = process.env.MAX_USD_PER_PAYMENT ?? "$0.10";

async function main(): Promise<void> {
  const dryRun = process.argv.includes("--dry-run");
  const site = "github-com";
  const endpoint = "search";
  const payload = {
    searchType: "repositories",
    query: "x402 mcp",
    maxResults: 3,
  };

  if (dryRun) {
    console.log("Running in --dry-run mode (no wallet signing, zero USDC spent).");
    await probeEndpoint(site, endpoint, payload);
    return;
  }

  const privateKey = process.env.EVM_PRIVATE_KEY as `0x${string}` | undefined;
  if (!privateKey || !privateKey.startsWith("0x")) {
    console.error("Missing EVM_PRIVATE_KEY (0x-prefixed). Use --dry-run for a free quote check.");
    process.exit(1);
  }

  const signer = privateKeyToAccount(privateKey);
  const client = new x402Client();
  client.setSpendControls({
    maxAmountPerPayment: MAX_USD_PER_PAYMENT,
  });
  // Register upto (pay-per-delivered-row via Permit2) and exact (EIP-3009)
  client.register("eip155:*", new UptoEvmScheme(signer));
  client.register("eip155:*", new ExactEvmScheme(signer));

  const fetchWithPayment = wrapFetchWithPayment(fetch, client);
  const httpClient = new x402HTTPClient(client);

  const url = `${BASE_URL}/s/${site}/v1/${endpoint}`;
  console.log(`Calling ${url} as ${signer.address} (cap: ${MAX_USD_PER_PAYMENT})...`);

  const response = await fetchWithPayment(url, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload),
  });

  const result = await httpClient.processResponse(response);
  console.log("HTTP status   :", response.status);
  console.log("Payment status:", result.paymentStatus);
  if (result.header) {
    console.log("Receipt       :", JSON.stringify(result.header, null, 2));
  }
  console.log("Body          :", JSON.stringify(result.body, null, 2));
}

main().catch((err) => {
  console.error(err);
  process.exit(1);
});
