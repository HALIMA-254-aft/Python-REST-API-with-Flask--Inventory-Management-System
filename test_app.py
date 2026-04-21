import pytest
from app import app
from models.inventory_models import inventory_db

@pytest.fixture
def client():
    app.config["TESTING"] = True
    return app.test_client()


@pytest.fixture(autouse=True)
def reset_db():
    inventory_db.clear()
    inventory_db.append({
        "id": 1,
        "product_name": "Test",
        "brand": "B",
        "price": 10,
        "stock": 5,
        "barcode": "111"
    })


def test_get_inventory(client):
    res = client.get("/inventory")
    assert res.status_code == 200


def test_add(client):
    res = client.post("/inventory", json={
        "product_name": "Milk",
        "brand": "B",
        "price": 5,
        "stock": 2
    })
    assert res.status_code == 201


def test_delete(client):
    res = client.delete("/inventory/1")
    assert res.status_code == 200