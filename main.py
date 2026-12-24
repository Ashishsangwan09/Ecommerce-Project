import hashlib
from fastapi import HTTPException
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
class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    email = Column(String, unique=True, index=True)
    password = Column(String)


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


class UserCreate(BaseModel):
    name: str
    email: str
    password: str

class UserLogin(BaseModel):
    email: str
    password: str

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

def hash_password(password: str):
    return hashlib.sha256(password.encode()).hexdigest()

@app.post("/signup")
def signup(user: UserCreate, db: Session = Depends(get_db)):
    existing = db.query(User).filter(User.email == user.email).first()
    if existing:
        raise HTTPException(status_code=400, detail="Email already registered")
    new_user = User(name=user.name, email=user.email, password=hash_password(user.password))
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return {"message": "Signup Done", "user_id": new_user.id, "name": new_user.name, "email": new_user.email}

@app.post("/login")
def login(user: UserLogin, db: Session = Depends(get_db)):
    db_user = db.query(User).filter(User.email == user.email).first()
    if not db_user or db_user.password != hash_password(user.password):
        raise HTTPException(status_code=401, detail="Invalid email or password")
    return {"message": "Login Done", "user_id": db_user.id, "name": db_user.name, "email": db_user.email}
# Add to Cart
@app.post("/cart")
def add_to_cart(cart: CartCreate, db: Session = Depends(get_db)):
    new_item = Cart(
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
    items = db.query(Cart).filter(Cart.user_id == user_id).all()
    return items