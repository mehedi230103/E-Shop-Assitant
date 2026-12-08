# Testing

## Complete Day 1 validation

Install dependencies using [setup](setup.md), then install the browser runner:

```powershell
.venv/Scripts/python.exe -m pip install -r test/browser/requirements.txt
.venv/Scripts/python.exe -m playwright install chromium
.venv/Scripts/python.exe test/tools/validate_day01.py
```

The runner performs backend tests, the static ORM/SQL contract check, migration-head inspection, frontend lint/types/tests/build, and real browser acceptance. It writes results under ignored `reports/day-01/`. CI executes the same runner.

The browser runner starts temporary loopback API and frontend servers, using the production frontend build. It checks desktop/mobile layout, keyboard access, the actual rewritten API response, database-unavailable readiness, security headers, malformed liveness data, and API-unavailable UI behavior. It terminates its child processes after the run. It does not connect to a hosted database or send email.

## Individual checks

```powershell
.venv/Scripts/python.exe -m pytest -q
.venv/Scripts/python.exe src/backend/scripts/validate_orm_schema.py
```

From `src/backend`:

```powershell
../../.venv/Scripts/python.exe -m alembic heads
```

From `src/frontend`:

```powershell
npm run lint
npm run typecheck
npm test
npm run build
```

## Evidence boundaries

Day 1 tests cover account validation, hashing, token expiry/rotation, session revocation, permissions, email encryption, audit orchestration, transaction behavior with controlled test repositories, API contracts, and the 46-table static model definition. Static migration inspection confirms a single revision head; it does not prove migrations run against PostgreSQL.

Hosted PostgreSQL schema acceptance belongs to Day 2. Real SMTP inbox acceptance belongs to Day 3. Live checkout/stock transaction and concurrency acceptance belongs to Day 10. External AI-provider acceptance belongs to Days 23–25. Deployed combined journeys belong to Day 28.

`requirements-dev.constraints.txt` records the Python 3.13 dependency versions used locally. Install with `-c` to constrain supported packages; platform-specific dependencies may differ. The frontend uses `package-lock.json` with `npm ci`.
