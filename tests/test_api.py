from fastapi.testclient import TestClient
from backend.app import app

client = TestClient(app)

def test_health_endpoint():
    response = client.get("/api/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"

def test_inventory_endpoint():
    response = client.get("/api/inventory")
    assert response.status_code == 200
    assert response.json()["count"] == 15

def test_search_endpoint():
    response = client.get("/api/inventory?q=keyboard")
    assert response.status_code == 200
    assert response.json()["count"] == 1

def test_reorder_endpoint():
    response = client.get("/api/reorder")
    assert response.status_code == 200
    assert all(row["recommended_qty"] > 0 for row in response.json()["items"])

def test_forecast_endpoint():
    response = client.get("/api/forecast/SKU-1001?days=10")
    assert response.status_code == 200
    assert len(response.json()["forecast"]) == 10
