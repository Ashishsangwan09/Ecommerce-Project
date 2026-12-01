from fastapi import FastAPI, Depends
from sqlalchemy import create_engine, Column, Integer, String, Float
from sqlalchemy.orm import sessionmaker, Session, declarative_base
from pydantic import BaseModel
class CartCreate(BaseModel):
    user_id:int
    product_id:int
    quantity:int=1

app = FastAPI(title="Ecommerce Mini Project")

# 1. Database Connect
DATABASE_URL = "sqlite:///./ecommerce.db"
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(bind=engine)
Base = declarative_base()

# 2. Table 
class Product(Base):
    __tablename__ = "products"
    id = Column(Integer, primary_key=True)
    name = Column(String)
    price = Column(Float)
    category = Column(String)

class Cart(Base):
    __tablename__ = "carts"
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer)
    product_id = Column(Integer)
    quantity = Column(Integer, default=1)

Base.metadata.create_all(bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

class ProductCreate(BaseModel):
    name: str
    price: float
    category: str

@app.get("/home")
def home():
    return {"message": "Ecommerce API Chal Rahi Hai"}

@app.get("/products")
def get_products(db: Session = Depends(get_db)):
    return db.query(Product).all()

@app.post("/products")
def create_product(p: ProductCreate, db: Session = Depends(get_db)):
    new_p = Product(name=p.name, price=p.price, category=p.category)
    db.add(new_p)
    db.commit()
    db.refresh(new_p)
    return new_p

@app.put("/products/{product_id}")
def update_product(product_id: int, p: ProductCreate, db: Session = Depends(get_db)):
    prod = db.query(Product).filter(Product.id == product_id).first()
    prod.name = p.name
    prod.price = p.price
    prod.category = p.category
    db.commit()
    return prod

@app.delete("/products/{product_id}")
def delete_product(product_id: int, db: Session = Depends(get_db)):
    db.query(Product).filter(Product.id == product_id).delete()
    db.commit()
    return {"message": "Deleted"}

@app.post("/signup")
def signup():
    return {"message": "Signup Done"}

@app.post("/login")
def login():
    return {"message": "Login Done"}
# Add to Cart
@app.post("/cart")
def add_to_cart(cart: CartCreate, db: Session = Depends(get_db)):
    new_item = models.Cart(
        user_id=cart.user_id,
        product_id=cart.product_id,
        quantity=cart.quantity
    )
    db.add(new_item)
    db.commit()
    db.refresh(new_item)
    return new_item

# View Cart
@app.get("/cart/{user_id}")
def view_cart(user_id: int, db: Session = Depends(get_db)):
    items = db.query(models.Cart).filter(models.Cart.user_id == user_id).all()
    return items