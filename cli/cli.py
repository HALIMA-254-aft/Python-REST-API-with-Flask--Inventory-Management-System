import requests
import argparse

BASE = "http://127.0.0.1:5000/inventory"


def add():
    data = {
        "product_name": input("Name: "),
        "brand": input("Brand: "),
        "price": float(input("Price: ")),
        "stock": int(input("Stock: ")),
        "barcode": input("Barcode: ")
    }
    print(requests.post(BASE, json=data).json())


def view():
    print(requests.get(BASE).json())


def update():
    item_id = input("ID: ")
    field = input("price/stock: ")
    value = input("Value: ")

    if field == "price":
        value = float(value)
    else:
        value = int(value)

    print(requests.patch(f"{BASE}/{item_id}", json={field: value}).json())


def delete():
    item_id = input("ID: ")
    print(requests.delete(f"{BASE}/{item_id}").json())


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--add", action="store_true")
    parser.add_argument("--view", action="store_true")
    parser.add_argument("--update", action="store_true")
    parser.add_argument("--delete", action="store_true")

    args = parser.parse_args()

    if args.add:
        add()
    elif args.view:
        view()
    elif args.update:
        update()
    elif args.delete:
        delete()
    else:
        parser.print_help()


if __name__ == "__main__":
    main()