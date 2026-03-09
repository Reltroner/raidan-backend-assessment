# pipeline-service/main.py

from fastapi import FastAPI
from database import Base, engine
from database import SessionLocal
from services.ingestion import fetch_all_customers, upsert_customers
from models.customer import Customer
from sqlalchemy import func

app = FastAPI()


@app.on_event("startup")
def startup():
    Base.metadata.create_all(bind=engine)


@app.get("/api/health")
def health():
    return {"status": "pipeline running"}

@app.post("/api/ingest")
def ingest():

    db = SessionLocal()

    customers = fetch_all_customers()

    processed = upsert_customers(db, customers)

    return {
        "status": "success",
        "records_processed": processed
    }

@app.get("/api/customers")
def get_customers(page: int = 1, limit: int = 10):

    db = SessionLocal()

    offset = (page - 1) * limit

    customers = db.query(Customer).offset(offset).limit(limit).all()

    return customers

@app.get("/api/customers/{customer_id}")
def get_customer(customer_id: str):

    db = SessionLocal()

    customer = db.get(Customer, customer_id)

    if not customer:
        return {"error": "Customer not found"}

    return customer

@app.get("/api/stats")
def get_stats():

    db = SessionLocal()

    total_customers = db.query(func.count(Customer.customer_id)).scalar()

    average_balance = db.query(func.avg(Customer.account_balance)).scalar()

    latest_customer = db.query(func.max(Customer.created_at)).scalar()

    return {
        "total_customers": total_customers,
        "average_balance": float(average_balance) if average_balance else 0,
        "latest_customer_created": latest_customer
    }