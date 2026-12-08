"""Run all Day 1 checks from this repository, stopping at the first failure."""
from __future__ import annotations

import json
import os
from pathlib import Path
import shutil
import socket
import subprocess
import sys
import time

ROOT = Path(__file__).resolve().parents[2]
FRONTEND = ROOT / "src" / "frontend"
REPORT = ROOT / "reports" / "day-01"


def free_port() -> int:
    with socket.socket() as listener:
        listener.bind(("127.0.0.1", 0))
        return listener.getsockname()[1]


def main() -> int:
    npm = shutil.which("npm.cmd" if os.name == "nt" else "npm")
    if not npm:
        raise RuntimeError("Install Node.js 22 and npm, then add them to PATH.")
    api_port = free_port()
    frontend_port = free_port()
    while frontend_port == api_port:
        frontend_port = free_port()
    env = os.environ.copy()
    env.pop("TEST_DATABASE_URL", None)
    env.update({"SMARTSTOCK_API_ORIGIN": f"http://127.0.0.1:{api_port}", "NEXT_TELEMETRY_DISABLED": "1"})
    checks = [
        ("backend", [sys.executable, "-m", "pytest", "-q"], ROOT),
        ("schema", [sys.executable, "src/backend/scripts/validate_orm_schema.py"], ROOT),
        ("migrations", [sys.executable, "-m", "alembic", "heads"], ROOT / "src" / "backend"),
        ("frontend-lint", [npm, "run", "lint"], FRONTEND),
        ("frontend-types", [npm, "run", "typecheck"], FRONTEND),
        ("frontend-tests", [npm, "test"], FRONTEND),
        ("frontend-build", [npm, "run", "build"], FRONTEND),
        ("browser", [sys.executable, "test/browser/day01.py", "--api-port", str(api_port), "--frontend-port", str(frontend_port)], ROOT),
    ]
    REPORT.mkdir(parents=True, exist_ok=True)
    results = []
    for name, command, directory in checks:
        print(f"Running {name}...", flush=True)
        started = time.monotonic()
        try:
            result = subprocess.run(command, cwd=directory, env=env, text=True, encoding="utf-8", errors="replace", stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=600)
            code, output = result.returncode, result.stdout
        except subprocess.TimeoutExpired:
            code, output = 124, "Check exceeded its 600-second time limit."
        (REPORT / f"{name}.log").write_text(output, encoding="utf-8")
        results.append({"check": name, "exit_code": code, "seconds": round(time.monotonic() - started, 2)})
        (REPORT / "validation.json").write_text(json.dumps({"day": 1, "status": "failed" if code else "running", "results": results}, indent=2) + "\n", encoding="utf-8")
        if code:
            print(output[-10000:])
            print(f"FAILED: {name}. Logs: reports/day-01/{name}.log", flush=True)
            return code
        print(f"Passed {name} ({results[-1]['seconds']}s).", flush=True)
    (REPORT / "validation.json").write_text(json.dumps({"day": 1, "status": "passed", "results": results}, indent=2) + "\n", encoding="utf-8")
    print("Day 1 validation passed. PostgreSQL, SMTP, and external AI acceptance remain scheduled.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
