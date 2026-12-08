"""Exercise the production frontend and real loopback API; no hosted services."""
from __future__ import annotations

import argparse
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import time
from urllib.error import URLError
from urllib.request import urlopen

from playwright.sync_api import expect, sync_playwright

ROOT = Path(__file__).resolve().parents[2]
FRONTEND = ROOT / "src" / "frontend"
REPORT = ROOT / "reports" / "day-01"


def wait_for(url: str, process: subprocess.Popen) -> None:
    deadline = time.monotonic() + 45
    while time.monotonic() < deadline:
        if process.poll() is not None:
            raise RuntimeError("Test server exited before it became available; inspect reports/day-01 logs.")
        try:
            with urlopen(url, timeout=2) as response:
                if response.status == 200:
                    return
        except (URLError, OSError):
            pass
        time.sleep(0.25)
    raise RuntimeError("Test server did not become available within 45 seconds.")


def stop(process: subprocess.Popen) -> None:
    if process.poll() is None:
        process.terminate()
        try:
            process.wait(timeout=10)
        except subprocess.TimeoutExpired:
            process.kill()
            process.wait(timeout=5)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--api-port", required=True, type=int)
    parser.add_argument("--frontend-port", required=True, type=int)
    args = parser.parse_args()
    REPORT.mkdir(parents=True, exist_ok=True)
    standalone = FRONTEND / ".next" / "standalone"
    if not (standalone / "server.js").is_file():
        raise RuntimeError("Build the frontend before browser acceptance.")
    shutil.copytree(FRONTEND / "public", standalone / "public", dirs_exist_ok=True)
    shutil.copytree(FRONTEND / ".next" / "static", standalone / ".next" / "static", dirs_exist_ok=True)
    node = shutil.which("node")
    if not node:
        raise RuntimeError("Node.js 22 must be available on PATH.")
    api_origin = f"http://127.0.0.1:{args.api_port}"
    web_origin = f"http://127.0.0.1:{args.frontend_port}"
    env = os.environ.copy()
    env.update({
        "APP_ENV": "test", "APP_DEBUG": "false", "APP_NAME": "SmartStock API",
        "DATABASE_URL": "postgresql+psycopg://day01:unused@127.0.0.1:1/unavailable",
        "DB_CONNECT_TIMEOUT": "1", "AUTH_JWT_SECRET_KEY": "browser-test-only-signing-key-at-least-32-bytes",
        "EMAIL_DELIVERY_MODE": "disabled", "EMAIL_OUTBOX_ENABLED": "false", "RATE_LIMIT_ENABLED": "false",
        "HOSTNAME": "127.0.0.1", "PORT": str(args.frontend_port), "NEXT_TELEMETRY_DISABLED": "1",
    })
    checks = []
    with (REPORT / "browser-api.log").open("w", encoding="utf-8") as api_log, (REPORT / "browser-frontend.log").open("w", encoding="utf-8") as web_log:
        api = subprocess.Popen([sys.executable, "-m", "uvicorn", "app.main:app", "--app-dir", str(ROOT / "src" / "backend"), "--host", "127.0.0.1", "--port", str(args.api_port)], cwd=ROOT, env=env, stdout=api_log, stderr=subprocess.STDOUT)
        web = None
        try:
            wait_for(api_origin + "/api/v1/health/live", api)
            web = subprocess.Popen([node, str(standalone / "server.js")], cwd=standalone, env=env, stdout=web_log, stderr=subprocess.STDOUT)
            wait_for(web_origin, web)
            with sync_playwright() as playwright:
                browser = playwright.chromium.launch()
                try:
                    page = browser.new_page(viewport={"width": 1440, "height": 1080})
                    errors = []
                    page.on("pageerror", lambda error: errors.append(str(error)))
                    page.goto(web_origin, wait_until="networkidle")
                    expect(page.get_by_role("heading", level=1)).to_contain_text("A clear foundation.")
                    page.keyboard.press("Tab")
                    expect(page.get_by_role("link", name="Skip to content")).to_be_focused()
                    page.keyboard.press("Enter")
                    assert page.evaluate("document.activeElement.id") == "main-content"
                    checks.append("desktop shell and keyboard skip link")
                    with page.expect_response("**/api/v1/health/live") as exchange:
                        page.get_by_role("button", name="Check API liveness").click()
                    response = exchange.value
                    assert response.status == 200
                    assert response.json() == {"status": "ok", "service": "SmartStock API"}
                    expect(page.get_by_role("status")).to_contain_text("SmartStock API is responding")
                    checks.append("browser -> Next.js rewrite -> real FastAPI -> rendered liveness")
                    ready = page.request.get(web_origin + "/api/v1/health/ready")
                    assert ready.status == 503
                    assert "no-store" in ready.headers["cache-control"]
                    assert "unavailable" in ready.text().lower()
                    checks.append("real database-unavailable readiness returns 503 without false success")
                    headers = page.request.get(web_origin).headers
                    assert headers["x-content-type-options"] == "nosniff"
                    assert headers["x-frame-options"] == "DENY"
                    assert "x-powered-by" not in headers
                    checks.append("frontend security headers")
                    page.screenshot(path=str(REPORT / "desktop.png"), full_page=True)
                    page.set_viewport_size({"width": 390, "height": 844})
                    assert page.evaluate("document.documentElement.scrollWidth <= window.innerWidth")
                    expect(page.get_by_role("button", name="Check API liveness")).to_be_visible()
                    page.screenshot(path=str(REPORT / "mobile.png"), full_page=True)
                    checks.append("mobile layout without horizontal overflow")
                    page.route("**/api/v1/health/live", lambda route: route.fulfill(status=200, json={"status": "not-ok"}))
                    page.get_by_role("button", name="Check API liveness").click()
                    expect(page.get_by_role("status")).to_contain_text("API unavailable")
                    page.unroute("**/api/v1/health/live")
                    checks.append("malformed liveness response rejected")
                    stop(api)
                    page.get_by_role("button", name="Check API liveness").click()
                    expect(page.get_by_role("status")).to_contain_text("API unavailable", timeout=10000)
                    checks.append("stopped API produces an honest unavailable state")
                    assert not errors, errors
                    checks.append("no uncaught browser errors")
                finally:
                    browser.close()
        finally:
            stop(api)
            if web is not None:
                stop(web)
    result = {"status": "passed", "checks": checks, "live_postgresql": "not performed", "smtp_delivery": "not performed", "external_ai": "not performed"}
    (REPORT / "browser.json").write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(f"Browser acceptance: {len(checks)} checks passed.")


if __name__ == "__main__":
    main()
