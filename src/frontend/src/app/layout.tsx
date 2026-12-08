import type { Metadata } from "next";
import type { ReactNode } from "react";
import "../../public/vendor/bootstrap-5.3.3.min.css";
import "./globals.css";

export const metadata: Metadata = {
  title: "SmartStock | Day 1 Foundation",
  description: "The account and security foundation for SmartStock, an AI-powered e-shopping, customer support, and management system.",
};

export default function RootLayout({ children }: { children: ReactNode }) {
  return (
    <html lang="en">
      <body>
        <a className="skip-link" href="#main-content">Skip to content</a>
        {children}
      </body>
    </html>
  );
}
