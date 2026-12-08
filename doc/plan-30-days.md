# 30-day implementation and publication plan

Each day adds a working, tested portion to the same new repository. Day 1 combines the former Days 1–7. Existing source is migrated in dependency order, with adaptations limited to the staged layout and module wiring.

| Day | Deliverable | Completion evidence |
|---|---|---|
| 01 | Repository, concise requirements/architecture, Next.js shell, FastAPI foundation, complete ORM and migrations, account/security API, email foundations, tests, CI. | Independent installation; backend and frontend checks; browser-to-API liveness. |
| 02 | Hosted PostgreSQL staging database, TLS configuration, baseline installation, migration execution, schema verification. | Connected database, verified schema and revision; no secrets committed. |
| 03 | Real SMTP sender, TLS, encrypted outbox, worker delivery and retries. | Verification/recovery messages reach a controlled real inbox; failed delivery recorded. |
| 04 | Customer profile, addresses, serviceability, email change. | API persistence on PostgreSQL; email-change delivery and token use. |
| 05 | Public catalog search, filters, variants, and availability. | Database-backed catalog API journeys. |
| 06 | Catalog administration and persistent media storage. | Authorized CRUD; rejected invalid uploads; durable media reads. |
| 07 | Inventory batches, movements, adjustments, and reports. | Stock invariants and permission tests. |
| 08 | Carts, totals, coupons, expiry-aware stock reservations. | Cart quotes and reservation expiry/availability checks. |
| 09 | COD checkout, idempotency, and customer orders. | Successful order placement; duplicate request replay. |
| 10 | Live database transaction and concurrency acceptance. | Rollback, concurrent checkout, overselling prevention, and idempotency on PostgreSQL. |
| 11 | Staff order processing, cancellation, and reservation expiry. | Valid state transitions and stock release. |
| 12 | Delivery assignment, tracking, COD collection, and outcomes. | Authorized delivery transitions and collection records. |
| 13 | Customer support tickets and help content API. | Customer ownership and staff support permissions. |
| 14 | Staff administration, invitations, audit access, and worker operations. | Role lifecycle; invitation reaches real inbox; audited changes. |
| 15 | Customer registration/login, recovery, verification, profile, and address screens. | Browser account flows with PostgreSQL and SMTP. |
| 16 | Staff shell, team administration, and session/security screens. | Browser permission checks and session revocation. |
| 17 | Customer storefront, search, catalog, and product screens. | Mobile/desktop catalog journeys. |
| 18 | Cart and checkout screens. | Browser order placement against the real backend. |
| 19 | Customer orders, tracking, and support screens. | Ownership-protected history and ticket journeys. |
| 20 | Staff catalog and inventory screens. | Browser catalog/media/stock operations. |
| 21 | Staff overview, orders, and delivery screens. | Operational browser journeys by role. |
| 22 | Staff support and knowledge-management screens. | Ticket handling and maintained knowledge publication. |
| 23 | Customer AI agent with an actual external provider and scoped conversations/tools. | Provider request succeeds; grounded catalog/order/help answers; customer isolation. |
| 24 | Management and support AI tools. | Actual-provider staff journeys; tool permissions and controlled actions. |
| 25 | Dedicated AI acceptance and failure testing. | Grounding, authorization, unavailable provider, timeouts, quotas, usage, and audit evidence. |
| 26 | Isolated browser demonstration of supported customer/staff journeys. | Tab-local demo state, explicit simulation labels, no real-service mutations. |
| 27 | Vercel frontend, hosted API, persistent media, email worker, CI, and environment configuration. | Build/deploy acceptance; real origins, TLS, cookies, CORS, and worker health. |
| 28 | Combined deployed end-to-end acceptance. | Deployed shopping/support/AI journeys using actual PostgreSQL, SMTP, and AI provider. |
| 29 | Recovery and operations. | Backup restoration, failure recovery, measured performance, monitoring, and budget controls. |
| 30 | Final documentation, diagrams, academic report of at most 20 A4 pages, and tested release. | Release checks, complete evidence register, polished report and source package. |

## Daily publication

1. Add the day's source, relevant tests, and concise documentation.
2. Run the day's checks and record actual results in `progress.md`.
3. Review changed files and ensure secrets, archives, dependencies, and reports are ignored.
4. Commit with a title such as `Day 01/30: account and security foundation` using the intended account's identity.
5. Push to the new account's repository after its destination is configured.

These are staged migration dates, not claims that existing code was originally authored on each day. Record real service acceptance on the day it is performed. Credentials and account access are supplied when the corresponding service is connected.
