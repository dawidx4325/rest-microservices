from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from starlette.requests import Request
import logging
import httpx

PRODUCTS_BASE_URL = "http://127.0.0.1:8001"

app = FastAPI(title="Warehouse Service", version="1.0.0")

logging.basicConfig(
    level=logging.INFO,
    format="[%(asctime)s] [%(levelname)s] %(name)s: %(message)s",
)
logger = logging.getLogger("warehouse")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

STOCK = {
    101: 15,
    102: 120,
    103: 7,
}

@app.middleware("http")
async def log_requests(request: Request, call_next):
    logger.info(f"INCOMING {request.method} {request.url.path}")
    response = await call_next(request)
    logger.info(f"RESPONSE {request.method} {request.url.path} -> {response.status_code}")
    return response

@app.get("/stock/{product_id}")
async def get_stock(product_id: int):
    url = f"{PRODUCTS_BASE_URL}/products/{product_id}"
    logger.info(f"Checking product via {url}")

    async with httpx.AsyncClient(timeout=5.0) as client:
        resp = await client.get(url)

    if resp.status_code == 404:
        logger.info(f"product {product_id} not found")
        raise HTTPException(status_code=404, detail="Product does not exist")

    if resp.status_code != 200:
        logger.error(f"Products service error: {resp.status_code}")
        raise HTTPException(status_code=502, detail="Upstream error")

    return {"productId": product_id, "quantity": STOCK.get(product_id, 0)}
