from flask import Flask, request, jsonify
from services import fetch_product_from_api

app = Flask(__name__)

# Mock inventory database
inventory_db = [
    {
        "id": 1,
        "product_name": "Organic Almond Milk",
        "brand": "Silk",
        "ingredients": "Filtered water, almonds, cane sugar",
        "price": 3.50,
        "stock": 20,
        "barcode": "1234567890123",
        "api_details": {}
    }
]

# ------------------- API Endpoints ------------------- #
@app.route("/inventory", methods=["GET"])
def get_inventory():
    return jsonify(inventory_db), 200

@app.route("/inventory/<int:item_id>", methods=["GET"])
def get_item(item_id):
    item = next((i for i in inventory_db if i["id"] == item_id), None)
    if item:
        return jsonify(item), 200
    return jsonify({"error": "Item not found"}), 404

@app.route("/inventory", methods=["POST"])
def add_item():
    data = request.json
    data["id"] = len(inventory_db) + 1
    # Enhance data with API if barcode or name provided
    api_info = fetch_product_from_api(barcode=data.get("barcode"), name=data.get("product_name"))
    if api_info:
        data["api_details"] = api_info
    inventory_db.append(data)
    return jsonify(data), 201

@app.route("/inventory/<int:item_id>", methods=["PATCH"])
def update_item(item_id):
    item = next((i for i in inventory_db if i["id"] == item_id), None)
    if not item:
        return jsonify({"error": "Item not found"}), 404
    for key in request.json:
        item[key] = request.json[key]
    return jsonify(item), 200

@app.route("/inventory/<int:item_id>", methods=["DELETE"])
def delete_item(item_id):
    item = next((i for i in inventory_db if i["id"] == item_id), None)
    if not item:
        return jsonify({"error": "Item not found"}), 404
    inventory_db.remove(item)
    return jsonify({"message": "Item deleted successfully"}), 200

if __name__ == "__main__":
    app.run(debug=True)