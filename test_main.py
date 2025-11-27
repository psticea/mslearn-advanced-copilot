from main import app
from fastapi.testclient import TestClient

client = TestClient(app)


def test_root():
    response = client.get("/")
    assert response.status_code == 200


def test_countries():
    response = client.get("/countries")
    assert response.status_code == 200

def test_cities_in_spain():
    response = client.get("/countries/Spain")
    assert response.status_code == 200
    assert isinstance(response.json(), list)  # Ensure the response is a list
    # Add expected cities for Spain based on your data
    expected_cities = ["Seville"]  # Update with actual cities
    assert sorted(response.json()) == sorted(expected_cities)