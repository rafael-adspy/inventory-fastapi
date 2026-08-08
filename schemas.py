from pydantic import BaseModel, Field
from enum import Enum


class Category(str, Enum):
    CONSTRUCTION = "Construction"
    HYDRAULIC = "Hydraulic"
    TOOLS = "Tools"
    PAINT = "Paint"
    FLOORING = "Flooring"

class ProductResponse(BaseModel):
    product_id: int
    name: str
    category: Category
    price: float
    inventory: int

class ProductCreate(BaseModel):
    name: str = Field(min_length=3, max_length=100)
    category: Category
    price: float = Field(gt=0)
    inventory: int = Field(ge=0)

class ProductUpdate(BaseModel):
    name: str = Field(min_length=3, max_length=100)
    category: Category
    price: float = Field(gt=0)
    inventory: int = Field(ge=0)