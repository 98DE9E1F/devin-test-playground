"""Tests for the FastAPI calculator API."""

import pytest
from fastapi.testclient import TestClient

from src.api import app


@pytest.fixture
def client():
    """Create a test client."""
    return TestClient(app)


@pytest.fixture(autouse=True)
def clear_state(client):
    """Clear calculator history before each test."""
    client.delete("/api/history")
    yield


class TestCalculateEndpoint:
    def test_add(self, client):
        resp = client.post("/api/calculate", json={
            "num1": 2, "num2": 3, "operator": "add"
        })
        assert resp.status_code == 200
        data = resp.json()
        assert data["result"] == 5
        assert "2" in data["expression"]

    def test_subtract(self, client):
        resp = client.post("/api/calculate", json={
            "num1": 10, "num2": 4, "operator": "subtract"
        })
        assert resp.status_code == 200
        assert resp.json()["result"] == 6

    def test_multiply(self, client):
        resp = client.post("/api/calculate", json={
            "num1": 3, "num2": 7, "operator": "multiply"
        })
        assert resp.status_code == 200
        assert resp.json()["result"] == 21

    def test_divide(self, client):
        resp = client.post("/api/calculate", json={
            "num1": 15, "num2": 3, "operator": "divide"
        })
        assert resp.status_code == 200
        assert resp.json()["result"] == 5.0

    def test_divide_by_zero(self, client):
        resp = client.post("/api/calculate", json={
            "num1": 10, "num2": 0, "operator": "divide"
        })
        assert resp.status_code == 400
        assert "zero" in resp.json()["detail"].lower()

    def test_invalid_operator(self, client):
        resp = client.post("/api/calculate", json={
            "num1": 1, "num2": 2, "operator": "power"
        })
        assert resp.status_code == 400

    def test_missing_fields(self, client):
        resp = client.post("/api/calculate", json={"num1": 1})
        assert resp.status_code == 422


class TestHistoryEndpoint:
    def test_empty_history(self, client):
        resp = client.get("/api/history")
        assert resp.status_code == 200
        assert resp.json()["history"] == []

    def test_history_after_calculation(self, client):
        client.post("/api/calculate", json={
            "num1": 1, "num2": 2, "operator": "add"
        })
        resp = client.get("/api/history")
        assert resp.status_code == 200
        assert len(resp.json()["history"]) == 1

    def test_clear_history(self, client):
        client.post("/api/calculate", json={
            "num1": 1, "num2": 2, "operator": "add"
        })
        resp = client.delete("/api/history")
        assert resp.status_code == 200

        resp = client.get("/api/history")
        assert resp.json()["history"] == []
