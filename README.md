# Ecommerce REST API

A backend REST API for an e-commerce application built with FastAPI, SQLAlchemy and SQLite.

## Features
- User signup and login with SHA-256 password hashing
- Product CRUD: create, view, update and delete products
- Cart management: add products to cart and view user cart
- Data validation with Pydantic schemas
- Interactive API testing with Swagger UI

## Tech Stack
- Python
- FastAPI
- SQLAlchemy
- SQLite
- Pydantic
- Uvicorn

## API Endpoints
| Method | Endpoint | Description |
| --- | --- | --- |
| POST | /signup | Register a new user |
| POST | /login | Login an existing user |
| GET | /products | Get all products |
| POST | /products | Add a new product |
| PUT | /products/{id} | Update a product |
| DELETE | /products/{id} | Delete a product |
| POST | /cart | Add product to cart |
| GET | /cart/{user_id} | View user cart |

## Run Locally
pip install -r requirements.txt

uvicorn main:app --reload

Then open: http://127.0.0.1:8000/docs