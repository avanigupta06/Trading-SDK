from fastapi import APIRouter
from app.storage.memory_db import INSTRUMENTS
from app.models.instrument import Instrument
from typing import List

router = APIRouter(tags=["Instruments"])

@router.get("/instruments", response_model=List[Instrument])
def get_instruments():
    """
    Fetch list of tradable instruments
    """
    return INSTRUMENTS
