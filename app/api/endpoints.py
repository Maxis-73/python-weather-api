from fastapi import APIRouter, Query, HTTPException, status
from typing import Optional
from datetime import datetime
from ..models.weather import WeatherResponse
from ..services.weather_service import get_weather_info
import unicodedata

router = APIRouter(prefix="/weather", tags=["Weather"])

@router.get("/{location}", response_model=WeatherResponse)
async def basic_weather_info(
    location: str,
    start_date_str: Optional[str] = Query(None, description="Start Date for Date Range"),
    end_date_str: Optional[str] = Query(None, description="End Date for Date Range")
):
    try:
        # 1. Normalize location
        location = normalize_location(location)

        # 2. Verify dates
        start_date = None
        end_date = None
        if start_date_str:
            start_date = datetime.strptime(start_date_str, "%Y-%m-%d")
        if end_date_str:
            end_date = datetime.strptime(end_date_str, "%Y-%m-%d")

        if (start_date is None) != (end_date is None):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Both start_date and end_date must be provided, or neither"
            )

        if start_date and end_date and end_date < start_date:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="The end_date cannot be less than the start_date"
            )

        # 3. Get information
        result = await get_weather_info(
            location,
            start_date.date() if start_date else None,
            end_date.date() if end_date else None,
        )

        # 4. Response
        return result
    except HTTPException:
        raise
    except Exception:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="An error has occurred"
        )

def normalize_location(location: str) -> str:
    location = location.lower()
    result = unicodedata.normalize('NFD', location)
    return ''.join(c for c in result if not unicodedata.combining(c))
