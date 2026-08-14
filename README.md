# ☕ CHAIVALA - FastAPI Menu Management API

## Overview

CHAIVALA is a backend web application built using FastAPI. It provides RESTful APIs for managing and retrieving café menu items such as chai, coffee, snacks, desserts, and beverages.

The project demonstrates FastAPI fundamentals including routing, query parameters, path parameters, Pydantic models, response validation, and automatic API documentation.

---

## Features

- View all menu items
- Search menu items by ID
- Filter menu items by category
- Pydantic data validation
- Structured API responses
- Swagger UI documentation
- ReDoc documentation
- Fast and lightweight architecture

---

## Tech Stack

- Python 3.8+
- FastAPI
- Pydantic
- Uvicorn

---

## Project Structure

```text
CHAIVALA/
│
├── main.py
├── models.py
├── data.py
├── requirements.txt
└── README.md
```

## Installation

### Clone Repository

```bash
git clone <repository-url>
cd CHAIVALA
```

### Create Virtual Environment

```bash
python -m venv envv
```

### Activate Virtual Environment

#### Windows

```bash
envv\Scripts\activate
```

### Install Dependencies

```bash
pip install fastapi uvicorn
```

### Save Dependencies

```bash
pip freeze > requirements.txt
```

---

## Run Application

```bash
uvicorn main:app --reload
```

Server URL:

```text
http://127.0.0.1:8000
```

---

## API Endpoints

### Home

```http
GET /
```

Response:

```json
{
  "message": "Welcome to CHAIVALA API"
}
```

---

### Get All Menu Items

```http
GET /menu
```

---

### Filter Menu By Category

```http
GET /menu?category=Chai
```

Example Categories:

- Chai
- Tea
- Coffee
- Snacks
- Dessert
- Beverages

---

### Search Menu Item By ID

```http
GET /menu/1
```

Response:

```json
{
  "id": 1,
  "name": "Masala Chai",
  "category": "Chai",
  "price": 20,
  "description": "Classic Indian masala chai with aromatic spices.",
  "available": true
}
```

---

## API Documentation

### Swagger UI

```text
http://127.0.0.1:8000/docs
```

### ReDoc

```text
http://127.0.0.1:8000/redoc
```

---

## Sample Menu Categories

- Chai
- Tea
- Coffee
- Snacks
- Dessert
- Beverages

---

## Learning Outcomes

This project demonstrates:

- FastAPI Fundamentals
- REST API Development
- Pydantic Models
- Query Parameters
- Path Parameters
- Response Models
- HTTP Exception Handling
- Automatic API Documentation

---

## Future Enhancements

- Add CRUD Operations
- MySQL/PostgreSQL Integration
- User Authentication
- Order Management
- Inventory Tracking
- Payment Integration
- Admin Dashboard

---

## Author

**Shaik Riyaz**

FastAPI-based backend project for learning modern Python web development and REST API design.
