/** Server-only rewrite destination. Never expose credentials through a URL. */
export function resolveApiOrigin(value: string | undefined): string {
  const raw = value?.trim() || "http://127.0.0.1:8000";
  let url: URL;
  try {
    url = new URL(raw);
  } catch {
    throw new Error("SMARTSTOCK_API_ORIGIN must be an HTTP(S) origin.");
  }
  if (
    !["http:", "https:"].includes(url.protocol) ||
    url.username || url.password || url.pathname !== "/" ||
    url.search || url.hash
  ) {
    throw new Error("SMARTSTOCK_API_ORIGIN must contain only scheme, host, and port.");
  }
  return url.origin;
}
