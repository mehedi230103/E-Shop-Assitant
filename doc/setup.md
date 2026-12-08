# Setup

Run commands from the `Modular Project` root unless a directory is stated. Quote paths containing spaces. Use Python 3.11–3.13, Node.js 22.13–22.x, npm, and Git.

## Install

```powershell
python -m venv .venv
.venv/Scripts/python.exe -m pip install -c src/backend/requirements-dev.constraints.txt -e "./src/backend[dev]"
Copy-Item src/backend/.env.example src/backend/.env
Copy-Item src/frontend/.env.example src/frontend/.env.local
Set-Location src/frontend
npm ci
```

On Linux/macOS, use `.venv/bin/python` instead of `.venv/Scripts/python.exe` and `cp` instead of `Copy-Item`. If Windows `python` launches the Store, use an installed compatible interpreter through `py` to create the environment.

Generate a local signing key with the command below and set `AUTH_JWT_SECRET_KEY` in `src/backend/.env`. Keep that file out of Git.

```powershell
.venv/Scripts/python.exe -c "import secrets; print(secrets.token_urlsafe(48))"
```

The local example disables email delivery, the outbox, and rate limiting. Staging and production settings require their secure configuration. Do not use the local example as production configuration.

## Start the API

From the repository root:

```powershell
.venv/Scripts/python.exe -m uvicorn app.main:app --app-dir src/backend --host 127.0.0.1 --port 8000
```

- Liveness: `http://127.0.0.1:8000/api/v1/health/live`
- Readiness: `http://127.0.0.1:8000/api/v1/health/ready`
- Local API reference: `http://127.0.0.1:8000/docs`

Liveness works without PostgreSQL. Readiness and persisted account operations require a connected, initialized database. Registration/recovery API behavior can be tested today using the automated fake-repository tests; sending real messages starts on Day 3.

## Start the frontend

In another terminal, from `src/frontend`:

```powershell
npm run dev
```

Open `http://localhost:3000`. The liveness button requests `/api/v1/health/live`; Next.js forwards it to `SMARTSTOCK_API_ORIGIN`. This setting is server-side and must contain only an HTTP(S) origin. Production builds embed the rewrite destination, so rebuild after changing it.

## Day 2 database sequence

Use a new disposable staging database. Save its TLS connection URL in the ignored backend environment file. Verify the target before running SQL.

1. Apply `src/database/postgresql/001_initial_schema.sql`.
2. Apply `src/database/postgresql/002_phase4_schema_hardening.sql`.
3. From `src/backend`, run `python scripts/stamp_baseline.py`. It verifies the live baseline before stamping `0001_phase4_baseline`.
4. From `src/backend`, run `python -m alembic upgrade head`.
5. From `src/backend`, run `python scripts/verify_live_schema.py` and record the result.

The first Alembic revision is a baseline marker, so `alembic upgrade head` alone cannot initialize an empty database. Later numbered SQL files are reference definitions for changes represented by migrations. Applying both routes duplicates those changes. Seed files are separate from schema installation.

This sequence is prepared for Day 2. Day 1 validation performs no schema installation or live database mutation.

## Publishing

The new folder is an independent Git repository. Its `origin` is `https://github.com/mehedi230103/E-Shop-Assitant.git`. The local author and committer identity is Mehedi, using the account's GitHub no-reply email. Authenticate as `mehedi230103` before pushing. The original application's commit history is not imported.

This folder's contents form the repository root. Only the Day 1 implementation and its supporting documentation are included. Dependencies, environment files, build output, reports, and archives are ignored. Run `git status` and review the staged changes before each daily commit.
