import type { NextConfig } from "next";
import { resolveApiOrigin } from "./config/api-origin.ts";

const apiOrigin = resolveApiOrigin(process.env.SMARTSTOCK_API_ORIGIN);
const nextConfig: NextConfig = {
  output: "standalone",
  poweredByHeader: false,
  reactStrictMode: true,
  async rewrites() {
    return [{ source: "/api/v1/:path*", destination: `${apiOrigin}/api/v1/:path*` }];
  },
  async headers() {
    return [
      { source: "/:path*", headers: [
        { key: "X-Content-Type-Options", value: "nosniff" },
        { key: "X-Frame-Options", value: "DENY" },
        { key: "Referrer-Policy", value: "strict-origin-when-cross-origin" },
      ] },
      { source: "/api/v1/:path*", headers: [
        { key: "Cache-Control", value: "private, no-store" },
      ] },
    ];
  },
};
export default nextConfig;
