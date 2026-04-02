import argparse
import requests
import json

BASE_URL = "http://127.0.0.1:5000/inventory"

def add_item():
    name = input("Product Name: ")
    brand = input("Brand: ")
    ingredients = input("Ingredients: ")
    price = float(input("Price: "))
    stock = int(input("Stock: "))
    barcode = input("Barcode (optional): ")
    payload = {
        "product_name": name,
        "brand": brand,
        "ingredients": ingredients,
        "price": price,
        "stock": stock,
        "barcode": barcode
    }
    res = requests.post(BASE_URL, json=payload)
    print(res.json())

def view_inventory():
    res = requests.get(BASE_URL)
    print(json.dumps(res.json(), indent=2))

def update_item():
    item_id = int(input("Enter Item ID to update: "))
    key = input("Field to update (price/stock): ")
    value = input("New value: ")
    try:
        value = float(value) if key == "price" else int(value)
    except ValueError:
        print("Invalid value")
        return
    payload = {key: value}
    res = requests.patch(f"{BASE_URL}/{item_id}", json=payload)
    print(res.json())

def delete_item():
    item_id = int(input("Enter Item ID to delete: "))
    res = requests.delete(f"{BASE_URL}/{item_id}")
    print(res.json())

def find_item_api():
    query = input("Enter product name or barcode to search: ")
    res = requests.get(BASE_URL)
    inventory = res.json()
    for item in inventory:
        if item["product_name"].lower() == query.lower() or item.get("barcode") == query:
            print(json.dumps(item, indent=2))
            return
    print("Item not found")

def main():
    parser = argparse.ArgumentParser(description="Inventory Management CLI")
    parser.add_argument("--add", action="store_true")
    parser.add_argument("--view", action="store_true")
    parser.add_argument("--update", action="store_true")
    parser.add_argument("--delete", action="store_true")
    parser.add_argument("--find", action="store_true")
    args = parser.parse_args()

    if args.add:
        add_item()
    elif args.view:
        view_inventory()
    elif args.update:
        update_item()
    elif args.delete:
        delete_item()
    elif args.find:
        find_item_api()
    else:
        parser.print_help()

if __name__ == "__main__":
    main()