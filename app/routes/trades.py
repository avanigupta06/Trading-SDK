from fastapi import APIRouter
from app.storage.memory_db import TRADES

router = APIRouter(tags=["Trades"])

@router.get("/trades")
def get_trades():
    return TRADES
