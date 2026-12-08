# SmartStock — Modular Project

AI-powered e-shopping, customer support, and management system.

This repository is the staged 30-day edition of SmartStock. Day 1 combines the original first seven foundation stages. The existing complete application remains in its own repository.

## Week 1

- Next.js application shell with a real API liveness check.
- FastAPI health, registration, customer/staff login, token refresh, logout, and session APIs.
- Password hashing, signed access tokens, refresh-token rotation, permissions, verification and password recovery.
- Encrypted email-outbox and authentication-audit foundations.
- Complete relational model registry, PostgreSQL reference SQL, and migration chain.
- Automated API/security tests, frontend checks, and browser acceptance.

Account persistence requires PostgreSQL. The Day 1 browser shell works without a database. Real PostgreSQL acceptance is Day 2; SMTP delivery is Day 3. The shopping UI and AI agent are introduced on their scheduled days.

## Layout

```text
src/
  frontend/             Next.js presentation layer
  backend/              FastAPI application and persistence layer
  database/postgresql/  Reference SQL definitions
test/
  backend/              API, account security, schema, and service tests
  frontend/             Frontend contract tests
  browser/              Real frontend/API browser acceptance
  tools/                Validation and publication checks
doc/                    Requirements, architecture, setup, tests, and daily plan
```

Use Python 3.11–3.13 and Node.js 22.13–22.x. Start with [setup](doc/setup.md), then run the checks in [testing](doc/testing.md).

## Documentation

- [Requirements](doc/requirements.md)
- [Architecture](doc/architecture.md)
- [30-day plan](doc/plan-30-days.md)
- [Current progress and evidence](doc/progress.md)
- [Source provenance](doc/day-01-manifest.json)

Publication target: [mehedi230103/E-Shop-Assitant](https://github.com/mehedi230103/E-Shop-Assitant). This staged edition starts with an independent Day 1 commit under Mehedi's Git identity. Keep real credentials in ignored environment files.
