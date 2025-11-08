from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from starlette.requests import Request
import logging

app = FastAPI(title="Products Service", version="1.0.0")

logging.basicConfig(
    level=logging.INFO,
    format="[%(asctime)s] [%(levelname)s] %(name)s: %(message)s",
)
logger = logging.getLogger("products")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

PRODUCTS = {
    101: {"id": 101, "name": "Laptop", "price": 4500.00},
    102: {"id": 102, "name": "Mysz bezprzewodowa", "price": 89.99},
    103: {"id": 103, "name": "Monitor 27''", "price": 999.00},
}

@app.middleware("http")
async def log_requests(request: Request, call_next):
    logger.info(f"INCOMING {request.method} {request.url.path}")
    response = await call_next(request)
    logger.info(f"RESPONSE {request.method} {request.url.path} -> {response.status_code}")
    return response

@app.get("/products/{id}")
async def get_product(id: int):
    product = PRODUCTS.get(id)
    if not product:
        logger.info(f"Product id={id} NOT FOUND")
        raise HTTPException(status_code=404, detail="Product not found")
    logger.info(f"Product id={id} FOUND")
    return product
