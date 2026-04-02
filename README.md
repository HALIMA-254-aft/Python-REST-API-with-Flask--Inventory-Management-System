# Python-REST-API-with-Flask--Inventory-Management-System
Inventory Management System
Project Overview

This is a Flask-based Inventory Management System for a small retail company. It allows employees to:

Add, edit, view, and delete inventory items.
Fetch real-time product data from the OpenFoodFacts API.
Interact with the system via a CLI tool.
Run unit tests to validate functionality.

The system is built with Flask, Python, and integrates external APIs. It is structured to simulate real-world inventory management for an e-commerce admin portal.

Features
REST API
Implements full CRUD operations:
GET /inventory → Fetch all items
GET /inventory/<id> → Fetch a single item
POST /inventory → Add a new item
PATCH /inventory/<id> → Update an existing item
DELETE /inventory/<id> → Remove an item
External API Integration
Fetch product details by barcode or product name from the OpenFoodFacts API.
Enhance inventory items with additional product data.
CLI Tool
Add, view, update, delete items.
Search for items using product name or barcode.
Interact with API endpoints directly from the command line.
Unit Testing
Test API endpoints (GET, POST, PATCH, DELETE).
Test external API interactions with unittest.mock.
Ensures robust, reliable application functionality.
Project Structure
inventory_management/
├─ app.py                  # Flask REST API
├─ services.py             # External API integration
├─ cli.py                  # CLI interface
├─ tests/
│  ├─ test_app.py          # API endpoint tests
│
├─ requirements.txt        # Python dependencies
├─ README.md               # Project documentation
└─ .venv/                  # Virtual environment
Installation and Setup
Clone the repository
git clone <your-repo-url>
cd inventory_management
Create a virtual environment
python -m venv .venv
Activate the virtual environment
# Linux / Mac
source .venv/bin/activate

# Windows
.venv\Scripts\activate
Install dependencies
pip install -r requirements.txt
Run the Flask server
python app.py
The server will run at: http://127.0.0.1:5000