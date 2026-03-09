# Customer Data Ingestion Pipeline

A containerized data ingestion pipeline that retrieves customer data from a mock REST API, processes it through a FastAPI service, and persists it into PostgreSQL.

This project was developed as part of a backend engineering technical assessment and emphasizes:

* **Deterministic infrastructure**
* **Clear service boundaries**
* **Reproducible local environments**
* **Operational observability**

The entire system can be started with a single command using Docker Compose.

---

# System Architecture

The system consists of three services orchestrated via Docker Compose.

```
Flask Mock API
        │
        │  paginated REST API
        ▼
FastAPI Pipeline Service
        │
        │  ingestion + transformation
        ▼
PostgreSQL Database
        │
        ▼
FastAPI Query + Stats Endpoints
```

---

# Services Overview

| Service          | Technology | Responsibility                                 |
| ---------------- | ---------- | ---------------------------------------------- |
| mock-server      | Flask      | Serves customer dataset via paginated REST API |
| pipeline-service | FastAPI    | Fetches data from the mock API and stores it   |
| postgres         | PostgreSQL | Stores processed customer records              |

All services run in isolated containers and communicate through the Docker network.

---

# Repository Structure

```
.
├── docker-compose.yml
├── README.md
├── .dockerignore
├── .env.example
│
├── mock-server
│   ├── app.py
│   ├── Dockerfile
│   ├── requirements.txt
│   └── data
│       ├── customers.json
│       └── generate_customers.py
│
└── pipeline-service
    ├── main.py
    ├── database.py
    ├── Dockerfile
    ├── requirements.txt
    ├── models
    │   └── customer.py
    └── services
        └── ingestion.py
```

---

# Design Principles

## Deterministic Infrastructure

The system is fully containerized and reproducible.

```
docker compose up --build
```

This command builds and runs:

* Flask API container
* FastAPI pipeline container
* PostgreSQL database container

---

## Service Isolation

Each component runs independently:

```
mock-server       → Flask API
pipeline-service  → FastAPI ingestion + query layer
postgres          → relational storage
```

Benefits:

* clearer responsibility boundaries
* easier debugging
* scalable architecture

---

## Database Readiness

The pipeline service waits for PostgreSQL using Docker health checks.

This avoids **startup race conditions** between services.

---

## Layered Backend Architecture

The FastAPI service follows a layered structure.

```
models/
    database entities

services/
    ingestion logic

database.py
    database connection and session

main.py
    API routes
```

This separation improves maintainability and testing.

---

# Quick Start

Clone the repository and start the system.

```
docker compose up --build
```

After startup the services will be available at:

| Service          | Address                                        |
| ---------------- | ---------------------------------------------- |
| Flask Mock API   | [http://localhost:5050](http://localhost:5050) |
| FastAPI Pipeline | [http://localhost:8000](http://localhost:8000) |
| PostgreSQL       | localhost:5432                                 |

---

# Environment Configuration

Copy the example environment file.

```
cp .env.example .env
```

Example configuration:

```
POSTGRES_USER=postgres
POSTGRES_PASSWORD=password
POSTGRES_DB=customer_db

DATABASE_URL=postgresql://postgres:password@postgres:5432/customer_db
MOCK_SERVER_URL=http://mock-server:5000
```

---

# API Endpoints

## Health Checks

Mock API

```
GET http://localhost:5050/api/health
```

Pipeline Service

```
GET http://localhost:8000/api/health
```

Response

```
{
  "status": "pipeline running"
}
```

---

# Data Ingestion

Trigger ingestion from the Flask API.

```
POST http://localhost:8000/api/ingest
```

Example

```
curl -X POST http://localhost:8000/api/ingest
```

Response

```
{
  "status": "success",
  "records_processed": 20
}
```

---

# Query Customers

Retrieve paginated customer data stored in PostgreSQL.

```
GET http://localhost:8000/api/customers?page=1&limit=5
```

Example response

```
[
  {
    "customer_id": "CUST-001",
    "first_name": "Jane",
    "last_name": "Garcia",
    "email": "jane.garcia1@example.com"
  }
]
```

---

# Get Single Customer

```
GET http://localhost:8000/api/customers/{customer_id}
```

Example

```
GET http://localhost:8000/api/customers/CUST-001
```

---

# Dataset Statistics

An additional observability endpoint provides aggregated statistics about the ingested dataset.

```
GET http://localhost:8000/api/stats
```

Example response

```
{
  "total_customers": 20,
  "average_balance": 4830.21,
  "latest_customer_created": "2026-03-09T14:11:51"
}
```

This endpoint demonstrates basic analytical querying and operational insight.

---

# Example Evaluator Workflow

Typical reviewer workflow:

Start system

```
docker compose up --build
```

Verify services

```
GET /api/health
```

Run ingestion

```
POST /api/ingest
```

Query data

```
GET /api/customers?page=1&limit=5
```

View statistics

```
GET /api/stats
```

---

# Technologies

* Python 3.11
* Flask
* FastAPI
* PostgreSQL
* SQLAlchemy
* Docker
* Docker Compose

---

# Possible Future Improvements

* asynchronous ingestion workers
* message queue integration
* ingestion retry strategy
* database migrations (Alembic)
* structured logging
* metrics and observability (Prometheus)
* pagination optimization

---

# Author

Backend Engineering Assessment Implementation.

