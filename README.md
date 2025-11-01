### Jos Market Produce API

A simple FastAPI service to manage vendors, produce, and orders for a Jos, Nigeria market.

#### Features (implemented)
1. POST "/vendors" : Register a new vendor
2. GET "/vendors" : List vendors
3. GET "/vendors/{vendor_id}" : Retrieve a vendor

 The Produce(filtering / sorting produce included) and Orders endpoints planned are in progress

#### Tech stack
- Python 3.8+
- FastAPI
- Uvicorn
- Pydantic

#### Prerequisites
1. Python 3.8 or higher 
2. Git



#### Setup & Run locally

1. Clone repository,change directory to market-api,install requirements and run program
```bash
git clone https://github.com/your-username/jos-market-api.git
cd market-api

pip install "fastapi[standard]"

uvicorn main:app --reload

```

#### Access the API documentation

Swagger UI : http://127.0.0.1:8000/docs

Postman

