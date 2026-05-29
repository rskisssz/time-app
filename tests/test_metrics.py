from app import app


def test_metrics_endpoint_returns_count():
    client = app.test_client()

    response = client.get("/metrics")

    assert response.status_code == 200

    data = response.get_json()

    assert "count" in data
    assert isinstance(data["count"], int)
    assert data["count"] == 50
