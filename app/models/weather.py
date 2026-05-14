from pydantic import BaseModel
from typing import Optional

class WeatherResponse(BaseModel):
    location: str
    resolver_address: str
    latitude: float
    longitude: float
    timezone: str
    description: str
    days_info: list[DayInfo]
    
class DayInfo(BaseModel):
    datetime: str
    maximun_temperature: float
    minimum_temperature: float
    temperature: float
    humidity: float
    description: str