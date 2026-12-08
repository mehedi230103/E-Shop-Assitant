"use client";

import { useState } from "react";
import { parseLiveness } from "@/lib/health";

export function ApiStatus() {
  const [busy, setBusy] = useState(false);
  const [message, setMessage] = useState("API connection has not been checked.");

  async function checkApi() {
    setBusy(true);
    setMessage("Checking the API…");
    try {
      const response = await fetch("/api/v1/health/live", {
        cache: "no-store",
        signal: AbortSignal.timeout(6000),
      });
      if (!response.ok) throw new Error("API unavailable");
      const result = parseLiveness(await response.json());
      setMessage(`${result.service} is responding. Database readiness is checked separately.`);
    } catch {
      setMessage("API unavailable. Start the backend and check its configured origin.");
    } finally {
      setBusy(false);
    }
  }

  return (
    <section className="connection" aria-labelledby="connection-title">
      <div>
        <h2 id="connection-title">API connection</h2>
        <p role="status" aria-live="polite">{message}</p>
      </div>
      <button type="button" onClick={checkApi} disabled={busy}>
        {busy ? "Checking…" : "Check API liveness"}
      </button>
    </section>
  );
}
