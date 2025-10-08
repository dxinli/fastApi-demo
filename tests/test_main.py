from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_read_main():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "Hello Bigger Applications!"}

def test_read_item():
    response = client.get("/items/plumbus", headers={"X-Token": "fake-super-secret-token"})
    assert response.status_code == 200
    assert response.json() == {
        "item_id": "plumbus",
        "name": "The great Plumbus",
    }

def test_read_item_bad_token():
    response = client.get("/items/plumbus", headers={"X-Token": "hailhydra"})
    assert response.status_code == 400
    assert response.json() == {"detail": "X-Token header invalid"}

def test_read_inexistent_item():
    response = client.get("/items/wubbalubbadubdub", headers={"X-Token": "fake-super-secret-token"})
    assert response.status_code == 404
    assert response.json() == {"detail": "Item not found"}

def test_create_item():
    response = client.post(
        "/items/",
        headers={"X-Token": "fake-super-secret-token"},
        json={"id": "foobar", "title": "Foo Bar", "description": "The Foo Barters"},
    )
    assert response.status_code == 200
    assert response.json() == {
        "id": "foobar",
        "title": "Foo Bar",
        "description": "The Foo Barters",
    }

def test_create_item_bad_token():
    response = client.post(
        "/items/",
        headers={"X-Token": "hailhydra"},
        json={"id": "bazz", "title": "Bazz", "description": "The Bazzers"},
    )
    assert response.status_code == 400
    assert response.json() == {"detail": "X-Token header invalid"}

def test_create_existing_item():
    response = client.post(
        "/items/",
        headers={"X-Token": "fake-super-secret-token"},
        json={
            "id": "plumbus",
            "title": "The Great Plumbus",
            "description": "There's one on every table.",
        },
    )
    assert response.status_code == 409
    assert response.json() == {"detail": "Item already exists"}
