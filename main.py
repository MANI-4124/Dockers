from database import engine
from models import Base, Customer
from fastapi import FastAPI
from sqlalchemy.orm import sessionmaker
from pydantic import BaseModel


class CustomerRequest(BaseModel):
    id: int
    name: str
    email: str


app = FastAPI()


@app.on_event("startup")
def startup():
    Base.metadata.create_all(bind=engine)


SessionLocal = sessionmaker(bind=engine)


@app.get("/")
def home():
    return {"message": "Customer API"}


@app.post("/customer")
def create_customer(customer: CustomerRequest):

    db = SessionLocal()

    try:
        new_customer = Customer(
            id=customer.id,
            name=customer.name,
            email=customer.email
        )

        db.add(new_customer)
        db.commit()

        return {"message": "Customer added"}

    finally:
        db.close()


@app.get("/customer/{customer_id}")
def get_customer(customer_id: int):

    db = SessionLocal()

    try:
        customer = db.query(Customer).filter(
            Customer.id == customer_id
        ).first()

        if customer:
            return {
                "id": customer.id,
                "name": customer.name,
                "email": customer.email
            }

        return {"message": "Customer not found"}

    finally:
        db.close()
