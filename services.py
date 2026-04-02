import requests

def fetch_product_from_api(barcode=None, name=None):
    try:
        if barcode:
            url = f"https://world.openfoodfacts.org/api/v0/product/{barcode}.json"
            res = requests.get(url, timeout=5)
            res.raise_for_status()
            data = res.json()
            return data.get("product", {})
        elif name:
            url = f"https://world.openfoodfacts.org/cgi/search.pl?search_terms={name}&search_simple=1&json=1"
            res = requests.get(url, timeout=5)
            res.raise_for_status()
            data = res.json()
            products = data.get("products", [])
            return products[0] if products else {}
    except Exception as e:
        print("API error:", e)
        return None