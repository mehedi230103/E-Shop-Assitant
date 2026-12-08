from pathlib import Path

import app.main


def test_application_is_loaded_from_modular_project():
    root = Path(__file__).resolve().parents[2]
    assert Path(app.main.__file__).is_relative_to(root / "src" / "backend")


def test_day01_exposes_account_and_health_routes_only(client):
    paths = client.get("/openapi.json").json()["paths"]
    assert "/api/v1/health/live" in paths
    assert "/api/v1/auth/refresh" in paths
    assert "/api/v1/auth/sessions" in paths
    assert all(path.startswith(("/api/v1/auth", "/api/v1/health/")) for path in paths)


def test_later_features_are_not_registered(client):
    for path in ("catalog/products", "customers/me/cart", "admin/orders", "customers/me/assistant"):
        assert client.get(f"/api/v1/{path}").status_code == 404


def test_unauthenticated_account_errors_cannot_be_cached(client):
    response = client.get("/api/v1/auth/me")
    assert response.status_code == 401
    assert "no-store" in response.headers["cache-control"]
    assert response.headers["pragma"] == "no-cache"


def test_liveness_response_cannot_be_cached(client):
    response = client.get("/api/v1/health/live")
    assert response.status_code == 200
    assert "no-store" in response.headers["cache-control"]
    assert response.headers["pragma"] == "no-cache"
