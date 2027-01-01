from fastapi.testclient import TestClient

from backend.app.main import app


client = TestClient(app)


def test_health_check():

    response = client.get("/health")

    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_get_deliveries():

    response = client.get("/deliveries/")

    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_get_delivery():

    response = client.get(
        "/deliveries/DEL-00001"
    )

    assert response.status_code == 200

    assert (
        response.json()["delivery_id"]
        == "DEL-00001"
    )


def test_delivery_not_found():

    response = client.get(
        "/deliveries/DEL-99999"
    )

    assert response.status_code == 404


def test_invalid_coordinates():

    response = client.patch(
        "/deliveries/DEL-00001/location",
        json={
            "latitude": 150,
            "longitude": 12.0,
            "status": "IN_TRANSIT",
            "progress_pct": 50
        }
    )

    assert response.status_code == 422


def test_invalid_progress():

    response = client.patch(
        "/deliveries/DEL-00001/location",
        json={
            "latitude": 48.5,
            "longitude": 12.0,
            "status": "IN_TRANSIT",
            "progress_pct": 150
        }
    )

    assert response.status_code == 422

def test_database_health():

    response = client.get("/health/database")

    assert response.status_code == 200

    assert response.json()["database"] == "connected"


def test_location_persistence():

    response = client.patch(
        "/deliveries/DEL-00001/location",
        json={
            "latitude": 48.48,
            "longitude": 12.02,
            "status": "IN_TRANSIT",
            "progress_pct": 80
        }
    )

    assert response.status_code == 200

    result = client.get(
        "/deliveries/DEL-00001/location"
    )

    assert result.status_code == 200

    assert result.json()["progress_pct"] == 80


def test_event_history():

    client.patch(
        "/deliveries/DEL-00001/location",
        json={
            "latitude": 48.48,
            "longitude": 12.02,
            "status": "IN_TRANSIT",
            "progress_pct": 80
        }
    )

    response = client.get(
        "/deliveries/DEL-00001/history"
    )

    assert response.status_code == 200

    assert len(response.json()) == 1

    assert response.json()[0]["progress_pct"] == 80
