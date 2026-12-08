# Essential requirements

## Purpose and roles

SmartStock supports online shopping, stock control, customer support, and AI-assisted management. Customers browse and order products. Staff manage assigned operations. Administrators manage access and store settings. The backend enforces each role's permissions.

## Functional requirements

| ID | Requirement | Scheduled scope |
|---|---|---|
| F01 | Register and authenticate customers; authenticate staff; renew and revoke sessions. | Day 1 API; Day 15 UI |
| F02 | Verify email ownership, recover passwords, hash secrets, record authentication events, and queue encrypted email. | Day 1 foundation; Day 3 real SMTP |
| F03 | Store customer profiles and addresses and determine delivery serviceability. | Days 4, 15 |
| F04 | Browse, search, and filter products and variants; let authorized staff maintain catalog records and media. | Days 5–6, 17, 20 |
| F05 | Track stock batches and movements; reserve available stock with expiry-aware allocation. | Days 7–8, 20 |
| F06 | Maintain carts, quote totals, place cash-on-delivery orders, and prevent duplicate checkout. | Days 8–10, 18 |
| F07 | Process, cancel, dispatch, and deliver orders; record delivery and COD outcomes. | Days 11–12, 19, 21 |
| F08 | Create and manage support tickets and maintained support knowledge. | Days 13, 19, 22 |
| F09 | Manage staff, invitations, permissions, audit history, and background work. | Days 14, 16 |
| F10 | Answer customer questions using permitted catalog, order, and support data through an AI agent. | Day 23 |
| F11 | Assist authorized staff with stock, orders, and support through controlled AI tools. | Day 24 |
| F12 | Provide an isolated demonstration and a tested hosted release. | Days 26–30 |

## Nonfunctional requirements

| ID | Requirement | Acceptance evidence |
|---|---|---|
| N01 | Enforce authentication and permissions on every private operation. | Denied-access tests, then deployed role journeys. |
| N02 | Protect passwords, tokens, cookies, and queued messages. Exclude credentials from Git. | Security tests and publication checks; TLS/cookie checks on deployed origins. |
| N03 | Commit related writes together and roll back failed operations. | Day 1 service tests; live transaction and concurrency acceptance on Day 10. |
| N04 | Return consistent validation/error responses with request identifiers. | API tests and browser failure checks. |
| N05 | Keep the interface usable on mobile, with keyboard access and visible status messages. | Browser checks at desktop/mobile sizes and keyboard navigation. |
| N06 | Distinguish process liveness from database readiness. | Liveness succeeds without PostgreSQL; readiness returns 503 when PostgreSQL is unavailable. |
| N07 | Make setup and validation repeatable from this repository alone. | Locked frontend install, backend dependency constraints, CI, and independent import checks. |
| N08 | Bound AI request size, time, usage, and tool authority. | Provider-backed acceptance and failure tests on Day 25. |
| N09 | Support monitored deployment and recovery. | Deployed journeys, backup restoration, and operational checks on Days 27–29. |

## Day 1 acceptance

The new folder runs independently. Frontend lint, types, contract tests, and production build pass. The selected backend tests and static schema checks pass. The browser reaches the real API through Next.js, renders liveness results, and handles API failure. No real database, SMTP, or AI-provider acceptance is claimed today.

Payments beyond cash on delivery and autonomous financial actions are outside this staged scope. AI tools must not bypass permissions or invent order and stock records.
