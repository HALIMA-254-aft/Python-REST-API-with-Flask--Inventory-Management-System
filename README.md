        Inventory Management System (Flask REST API)

A Flask-based REST API for managing an inventory system with external product data integration using the OpenFoodFacts API. The system also includes a CLI tool for interacting with the API and unit tests for validation.




              Features
Full CRUD REST API (Create, Read, Update, Delete)
External API integration (OpenFoodFacts)
CLI tool for interacting with the API
Mock in-memory database
Unit testing with pytest
Modular project structure (routes, services, models, cli)
            
            
            
            Project Structure
inventory-management-system/
│
├── app.py
├── routes/
│   └── inventory_routes.py
│
├── models/
│   └── inventory_model.py
│
├── services/
│   └── openfood_service.py
│
├── cli/
│   └── cli.py
│
├
│── test_app.py
│
├── requirements.txt
└── README.md




        Installation & Setup
  1. Clone the repository

git clone https://github.com/HALIMA-254-aft/Python-REST-API-with-Flask--Inventory-Management-System/blob/main/database.py

cd inventory-management-system

   2. Create virtual environment
python3 -m venv .venv

source .venv/bin/activate

    3. Install dependencies
pip install -r requirements.txt

    4. Run the Flask server
python3 app.py

Server runs on:

http://127.0.0.1:5000


      API Endpoints
   Get all items
GET /inventory

   Get single item
GET /inventory/<id>

   Add new item
POST /inventory

Request Body:

{
  "product_name": "Milk",
  "brand": "BrandX",
  "price": 10.5,
  "stock": 5,
  "barcode": "123456789"
}
🔹 Update item
PATCH /inventory/<id>

Request Body:

{
  "price": 15.0,
  "stock": 10
}


  Delete item
DELETE /inventory/<id>

   External API Integration

This project uses OpenFoodFacts API to fetch product details using barcode or product name.

Example API call:

https://world.openfoodfacts.org/api/v0/product/<barcode>.json

What it returns:

Product name
Brand
Ingredients
Additional product metadata


   CLI Usage

Run CLI commands:

python3 cli/cli.py --add
python3 cli/cli.py --view
python3 cli/cli.py --update
python3 cli/cli.py --delete


Example workflow:
Add product via CLI
View inventory
Update stock or price
Delete item


Running Tests

Run all tests using pytest:
pytest

Tests include:

-API endpoint testing
-CRUD operations
-Data validation
-Tech Stack
-Python 3
-Flask
-Requests
-Pytest
-OpenFoodFacts API
