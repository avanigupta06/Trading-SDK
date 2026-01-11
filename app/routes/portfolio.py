from fastapi import APIRouter
from app.storage.memory_db import PORTFOLIO

router = APIRouter(tags=["Portfolio"])

@router.get("/portfolio")
def get_portfolio():
    """
    Fetch current portfolio holdings
    """
    return list(PORTFOLIO.values())
