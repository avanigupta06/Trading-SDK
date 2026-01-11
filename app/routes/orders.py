from fastapi import APIRouter, HTTPException
from app.models.order import OrderRequest
from app.services.order_service import place_order
from app.storage.memory_db import ORDERS

router = APIRouter(tags=["Orders"])

@router.post("/orders")
def create_order(order: OrderRequest):
    return place_order(order)

@router.get("/orders/{order_id}")
def get_order_status(order_id: str):
    if order_id not in ORDERS:
        raise HTTPException(status_code=404, detail="Order not found")
    return ORDERS[order_id]
