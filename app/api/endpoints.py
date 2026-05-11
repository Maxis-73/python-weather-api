from fastapi import APIRouter, Query
from typing import Optional

router = APIRouter(prefix="/weather", tags=["Weather"])

@router.get("/{location}")
async def basic_weather_info(
    location: str,
    start_date: Optional[str] = Query(None, description="Start Date for Date Range"),
    end_date: Optional[str] = Query(None, description="End Date for Date Range")
):
    pass