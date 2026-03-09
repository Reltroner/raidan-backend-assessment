# mock-server/data/generate_customers.py

import json
import random
from datetime import datetime, timedelta

first_names = [
    "John", "Jane", "Michael", "Sarah", "David",
    "Emily", "Robert", "Olivia", "Daniel", "Sophia",
    "James", "Emma", "William", "Ava", "Benjamin",
    "Mia", "Lucas", "Charlotte", "Henry", "Amelia"
]

last_names = [
    "Smith", "Johnson", "Brown", "Williams", "Jones",
    "Garcia", "Miller", "Davis", "Rodriguez", "Martinez"
]

streets = [
    "Main St", "Broadway", "Oak Ave", "Pine St",
    "Maple Rd", "Cedar Ln", "Elm St", "Washington Ave"
]

def random_date(start_year=1960, end_year=2000):
    start = datetime(start_year, 1, 1)
    end = datetime(end_year, 12, 31)
    delta = end - start
    return (start + timedelta(days=random.randint(0, delta.days))).date()

customers = []

for i in range(1, 21):
    first = random.choice(first_names)
    last = random.choice(last_names)

    customer = {
        "customer_id": f"CUST-{i:03d}",
        "first_name": first,
        "last_name": last,
        "email": f"{first.lower()}.{last.lower()}{i}@example.com",
        "phone": f"+1-555-{random.randint(1000,9999)}",
        "address": f"{random.randint(100,999)} {random.choice(streets)}",
        "date_of_birth": str(random_date()),
        "account_balance": round(random.uniform(100, 10000), 2),
        "created_at": datetime.utcnow().isoformat()
    }

    customers.append(customer)

with open("customers.json", "w") as f:
    json.dump(customers, f, indent=2)

print("customers.json generated with", len(customers), "records")