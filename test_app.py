import pytest
from app import app, inventory_db

@pytest.fixture
def client():
    app.config["TESTING"] = True
    with app.test_client() as client:
        yield client

def test_get_inventory(client):
    res = client.get("/inventory")
    assert res.status_code == 200

def test_add_item(client):
    res = client.post("/inventory", json={
        "product_name": "Test Product",
        "brand": "BrandX",
        "ingredients": "Something",
        "price": 5.0,
        "stock": 10,
        "barcode": "000111222333"
    })
    assert res.status_code == 201
    assert res.json["product_name"] == "Test Product"

def test_delete_item(client):
    # Add item first
    res = client.post("/inventory", json={
        "product_name": "DeleteMe",
        "brand": "BrandDel",
        "ingredients": "Stuff",
        "price": 1.0,
        "stock": 1
    })
    item_id = res.json["id"]
    del_res = client.delete(f"/inventory/{item_id}")
    assert del_res.status_code == 200