# Architecture

SmartStock uses a three-tier architecture. The backend is one modular application, deployed as one service. Modules organize business capabilities inside that service.

```mermaid
flowchart LR
    Browser[Customer or staff browser] --> Web[Next.js frontend]
    Web -->|Same-origin /api/v1 requests| API[FastAPI backend]
    API --> DB[(PostgreSQL)]
    API --> AI[AI provider]
    API --> Mail[SMTP service]
```

## Presentation

Next.js serves pages and interactive components. Its server forwards `/api/v1/*` to the configured FastAPI origin. The browser uses the frontend origin. Backend secrets stay outside client bundles. Day 1 includes the application shell and an API liveness button. Account screens arrive on Day 15.

## Application

FastAPI validates requests, authenticates users, checks permissions, and invokes business services. Services use repositories to read and write PostgreSQL. A shared transaction groups related writes. Dependency functions assemble services per request; they do not contain business rules.

Day 1 registers health and account/session endpoints. Catalog, inventory, cart, orders, delivery, support, staff administration, and AI capabilities enter on their scheduled days. The staff administration service is retained because account invitation acceptance depends on it; administrative staff endpoints are not registered yet.

## Data

SQLAlchemy describes the relational schema. Alembic records schema revisions. The complete model registry and migration chain are included together because models reference one another across features. Their presence does not make later feature APIs available.

The initial Alembic revision records an existing baseline. It does not create the initial tables. Day 2 installs the baseline SQL, verifies it, records the baseline revision, and applies later migrations. See [setup](setup.md).

## Security and integrations

The backend retains Argon2 password hashing, signed short-lived access tokens, persisted refresh-token rotation, session revocation, and role permissions. Refresh cookies are HttpOnly and use Secure settings in staging and production. Origin checks protect cookie-based refresh/logout operations. Account responses are not cached.

Verification and recovery tokens are single-use and stored as hashes. Queued email payloads use encryption when the outbox is enabled. The email worker processes database-backed jobs; real SMTP verification is Day 3. PostgreSQL-backed rate limiting is required by production settings.

The AI provider remains a backend integration. Future AI tools will apply the same authentication, permissions, and transaction rules as ordinary API requests. Provider-backed acceptance belongs to Days 23–25.

## Deployment

The intended deployment is Next.js on Vercel, a hosted FastAPI service, hosted PostgreSQL, persistent media storage, and an email worker. Hosting is implemented on Day 27. Day 1 does not change the existing SmartStock deployment.
