import psycopg
from fastapi import APIRouter, HTTPException
from schemas import (
    ProductResponse,
    ProductCreate,
    ProductUpdate,
    )
from database import (
    list_products as list_products_db,
    create_product as create_product_db,
    update_product as update_product_db,
    delete_product as delete_product_db
    )

router = APIRouter()

@router.get("/products",
            status_code=200,
            response_model=list[ProductResponse],
            summary="Return all products from the database."
            )
def list_products():
    """Return all products from the database."""
    try:
        products = list_products_db()
        return products

    except psycopg.Error as error:
        print(error)
        raise HTTPException(
            status_code=500,
            detail="Failed to list products."
        )

@router.post("/products",
             status_code=201,
             response_model=ProductResponse,
             summary="Create a new product."
             )
def create_product(product: ProductCreate):
    """Create a new product."""
    try:
        new_product = create_product_db(
            product.name,
            product.category,
            product.price,
            product.inventory
        )
        return new_product

    except psycopg.errors.UniqueViolation:
        raise HTTPException(
            status_code=409,
            detail="Product already exists."
        )

    except psycopg.Error:
        raise HTTPException(
            status_code=500,
            detail="Failed to create product."
        )

@router.put("/products/{product_id}",
            status_code=200,
            response_model=ProductResponse,
            summary="Update a product."
            )
def update_product(product_id: int, product: ProductUpdate):
    """Update a product."""
    try:
        updated_product = update_product_db(
            product_id,
            product.name,
            product.category,
            product.price,
            product.inventory
        )

        if updated_product is None:
            raise HTTPException(
                status_code=404,
                detail="Product not found."
            )
        return updated_product

    except psycopg.errors.UniqueViolation:
        raise HTTPException(
            status_code=409,
            detail="Product already exists."
        )

    except psycopg.Error:
        raise HTTPException(
            status_code=500,
            detail="Failed to update product."
        )

@router.delete("/products/{product_id}",
               status_code=200,
               response_model=ProductResponse,
               summary="Delete a product."
               )
def delete_product(product_id: int):
    """Delete a product."""
    try:
        deleted_product = delete_product_db(product_id)

        if deleted_product is None:
            raise HTTPException(
                status_code=404,
                detail="Product not found."
            )
        return deleted_product

    except psycopg.Error:
        raise HTTPException(
            status_code=500,
            detail="Failed to delete product."
        )