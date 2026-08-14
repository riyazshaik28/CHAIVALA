from fastapi import FastAPI, HTTPException, Query
from data import menu_items
from models import MenuItem, MenuResponse
from typing import Optional

app = FastAPI(
    title="CHAIVALA",
    description=(
        "CHAIVALA is a backend web application developed using FastAPI, "
        "a modern and high-performance Python framework for building RESTful APIs. "
        "The project is designed to manage and streamline operations related to a tea shop "
        "or café business by providing fast, scalable, and secure API services."
    ),
    docs_url="/docs",
    redoc_url="/redoc",
    openapi_url="/openapi.json"
)


@app.get("/")
def home():
    return {
        "message": "Welcome to CHAIVALA API",
        "docs": "/docs"
    }


@app.get("/menu", response_model=MenuResponse)
def get_menu(
    category: Optional[str] = Query(
    None,
    description="Filter by category"
)
):
    if category:
        filtered = [
            item for item in menu_items
            if item["category"].lower() == category.lower()
        ]

        if not filtered:
            raise HTTPException(
                status_code=404,
                detail=f"No menu items found in category '{category}'"
            )

        return MenuResponse(
            count=len(filtered),
            items=filtered
        )

    return MenuResponse(
        count=len(menu_items),
        items=menu_items
    )


@app.get("/menu/{id}", response_model=MenuItem)
def search_by_id(id: int):
    for item in menu_items:
        if item["id"] == id:
            return item

    raise HTTPException(
        status_code=404,
        detail=f"Menu item with ID {id} not found"
    )