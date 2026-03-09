# pipeline-service/services/ingestion.py

import requests
from sqlalchemy.orm import Session
from models.customer import Customer

FLASK_API = "http://mock-server:5000/api/customers"


def fetch_all_customers():
    page = 1
    limit = 10
    customers = []

    while True:
        response = requests.get(FLASK_API, params={"page": page, "limit": limit})
        data = response.json()

        customers.extend(data["data"])

        if len(data["data"]) < limit:
            break

        page += 1

    return customers


def upsert_customers(db: Session, customers):
    count = 0

    for c in customers:

        existing = db.get(Customer, c["customer_id"])

        if existing:
            for key, value in c.items():
                setattr(existing, key, value)
        else:
            customer = Customer(**c)
            db.add(customer)

        count += 1

    db.commit()

    return count