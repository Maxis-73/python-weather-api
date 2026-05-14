from ..models.weather import WeatherResponse, DayInfo
from ..core.settings import settings
import httpx

async def get_weather_info(location: str, start_date, end_date) -> WeatherResponse:
    url = f"https://weather.visualcrossing.com/VisualCrossingWebServices/rest/services/timeline/{location}"
    params = {"key": settings.WEATHER_API_KEY}

    if start_date and end_date:
        url = f"{url}/{start_date}/{end_date}"

    async with httpx.AsyncClient() as client:
        response = await client.get(url, params=params)
        response.raise_for_status

    response_json = response.json()
    days = response_json.get("days", [])
    days_info = []

    for day in days:
        day_aux = DayInfo(
            datetime = day.get("datetime", ""),
            maximun_temperature = day.get("tempmax", 0),
            minimum_temperature = day.get("tempmin", 0),
            temperature = day.get("temp", 0),
            humidity = day.get("humidity", 0),
            description = day.get("description", "")
        )
        days_info.append(day_aux)

    result = WeatherResponse(
        location = location,
        resolver_address = response_json.get("resolvedAddress", ""),
        latitude = response_json.get("latitude", 0),
        longitude = response_json.get("longitude", 0),
        timezone = response_json.get("timezone", ""),
        description = response_json.get("description", ""),
        days_info = days_info
    )

    return result