import psycopg
from models import Product
from config import DB_CONFIG

PRODUCTS_COLUMNS = "id, name, category, price, inventory"

def get_connection():
    """Return a connection to the PostgreSQL database."""
    return psycopg.connect(**DB_CONFIG)

def row_to_product(row) -> Product | None:
    """Convert a database row into a Product object."""
    if row is None:
        return None

    return Product(
        product_id=row[0],
        name=row[1],
        category=row[2],
        price=row[3],
        inventory=row[4]
    )

def list_products():
    """List all products."""
    with get_connection() as conn, conn.cursor() as cursor:
        cursor.execute(
            f"SELECT {PRODUCTS_COLUMNS} FROM products"
        )
        products = cursor.fetchall()

        return [row_to_product(row) for row in products]


def create_product(
        name: str,
        category: str,
        price: float,
        inventory: int,
    ) -> Product:
    """Create a new product."""
    with get_connection() as conn, conn.cursor() as cursor:
        cursor.execute(f"""
            INSERT INTO products(name, category, price, inventory)
            VALUES(%s, %s, %s, %s)
            RETURNING {PRODUCTS_COLUMNS}""",
                       (name, category, price, inventory)
             )
        new_product = cursor.fetchone()
        conn.commit()

        return row_to_product(new_product)

def update_product(product_id: int,
                   name: str,
                   category: str,
                   price: float,
                   inventory: int,
                   ) -> Product:
    """Update a product."""
    with get_connection() as conn, conn.cursor() as cursor:
        cursor.execute(
            f"""UPDATE products
            SET name = %s,
            category = %s,
            price = %s,
            inventory = %s
            WHERE id = %s
            RETURNING {PRODUCTS_COLUMNS}""",
            (name, category, price, inventory, product_id)
        )
        updated_product = cursor.fetchone()
        conn.commit()

        return row_to_product(updated_product)

def delete_product(product_id: int,
                   ) -> Product:
    """Delete a product."""
    with get_connection() as conn, conn.cursor() as cursor:
        cursor.execute(
            f"""DELETE FROM products
            WHERE id = %s
            RETURNING {PRODUCTS_COLUMNS}""",
            (product_id,)
        )
        deleted_product = cursor.fetchone()
        conn.commit()

        return row_to_product(deleted_product)
