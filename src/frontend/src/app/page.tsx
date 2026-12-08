import Link from "next/link";
import { ApiStatus } from "@/components/api-status";

const layers = [
  { number: "01", name: "Next.js", role: "Presentation", detail: "A responsive web interface for customers and staff." },
  { number: "02", name: "FastAPI", role: "Application", detail: "Account security and business rules, with AI and email integrations." },
  { number: "03", name: "PostgreSQL", role: "Data", detail: "A shared relational database. Hosted connection is scheduled for Day 2." },
];

export default function Home() {
  return (
    <div className="container site-shell">
      <header className="site-header">
        <Link className="brand" href="/" aria-label="SmartStock home"><span className="brand-mark" aria-hidden="true">S</span>SmartStock</Link>
        <span className="day-label">DAY 01 / 30</span>
      </header>
      <main id="main-content" tabIndex={-1}>
        <section className="hero" aria-labelledby="page-title">
          <p className="eyebrow">AI-POWERED E-SHOPPING</p>
          <h1 id="page-title">A clear foundation.<br /><span>A smarter store.</span></h1>
          <p className="intro">SmartStock brings shopping, stock management, and AI-assisted customer support into one system.</p>
          <p className="scope">Day 1 establishes the application shell and account API. Shopping screens and the AI agent arrive in later stages.</p>
        </section>
        <section aria-labelledby="architecture-title">
          <div className="section-heading"><h2 id="architecture-title">Three layers. One application.</h2><span>Architecture</span></div>
          <div className="layer-grid">
            {layers.map((layer) => (
              <article className="layer-card" key={layer.number}>
                <span className="layer-number">{layer.number}</span>
                <p className="layer-role">{layer.role}</p>
                <h3>{layer.name}</h3>
                <p>{layer.detail}</p>
              </article>
            ))}
          </div>
        </section>
        <ApiStatus />
        <section className="next-stage" aria-labelledby="next-title">
          <div><p className="eyebrow">THE NEXT STEP</p><h2 id="next-title">Connect the database.</h2></div>
          <p>Day 2 connects hosted PostgreSQL and verifies the schema and migrations. Day 3 verifies real email delivery.</p>
        </section>
      </main>
      <footer>SmartStock <span>Customer Support &amp; Management System</span></footer>
    </div>
  );
}
