from flask import Blueprint, request, jsonify
from models.inventory_models import inventory_db
from services.openfood_service import fetch_product_from_api

inventory_bp = Blueprint("inventory_bp", __name__)

# GET ALL
@inventory_bp.route("/inventory", methods=["GET"])
def get_inventory():
    return jsonify(inventory_db), 200


# GET ONE
@inventory_bp.route("/inventory/<int:item_id>", methods=["GET"])
def get_item(item_id):
    item = next((i for i in inventory_db if i["id"] == item_id), None)
    if not item:
        return jsonify({"error": "Item not found"}), 404
    return jsonify(item), 200


# POST
@inventory_bp.route("/inventory", methods=["POST"])
def add_item():
    data = request.get_json()

    if not data:
        return jsonify({"error": "Invalid input"}), 400

    new_id = max([i["id"] for i in inventory_db], default=0) + 1

    api_data = fetch_product_from_api(data.get("barcode"))

    new_item = {
        "id": new_id,
        "product_name": data.get("product_name"),
        "brand": data.get("brand"),
        "price": data.get("price"),
        "stock": data.get("stock"),
        "barcode": data.get("barcode"),
        "api_details": api_data
    }

    inventory_db.append(new_item)
    return jsonify(new_item), 201


# PATCH
@inventory_bp.route("/inventory/<int:item_id>", methods=["PATCH"])
def update_item(item_id):
    item = next((i for i in inventory_db if i["id"] == item_id), None)

    if not item:
        return jsonify({"error": "Item not found"}), 404

    data = request.get_json()
    allowed = ["price", "stock"]

    for key in allowed:
        if key in data:
            item[key] = data[key]

    return jsonify(item), 200


# DELETE
@inventory_bp.route("/inventory/<int:item_id>", methods=["DELETE"])
def delete_item(item_id):
    item = next((i for i in inventory_db if i["id"] == item_id), None)

    if not item:
        return jsonify({"error": "Item not found"}), 404

    inventory_db.remove(item)
    return jsonify({"message": "Deleted successfully"}), 200