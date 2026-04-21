import requests

def fetch_product_from_api(barcode=None):
    try:
        if not barcode:
            return None

        url = f"https://world.openfoodfacts.org/api/v0/product/{barcode}.json"
        res = requests.get(url, timeout=5)
        res.raise_for_status()

        data = res.json()
        product = data.get("product", {})

        return {
            "product_name": product.get("product_name"),
            "brand": product.get("brands"),
            "ingredients": product.get("ingredients_text")
        }

    except Exception:
        return None