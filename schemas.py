from pydantic import BaseModel

class ProductCreate(BaseModel):
    name: str
    price: float
    description: str

class ProductResponse(ProductCreate):
    id: int
    class Config:
        from_attributes = True

class UserCreate(BaseModel):
    name: str
    email: str
    password: str

class UserLogin(BaseModel):
    email: str
    password: str

    class CartCreate(BaseModel):
    user_id: int
    product_id: int
    quantity: int = 1

class CartResponse(CartCreate):
    id: int
    class Config:
        from_attributes = True