from fastapi import APIRouter
from app.services.weather_service import fetch_weather, generate_alert

router = APIRouter()


@router.get("/weather-alert")
def weather_alert(city: str):

    weather = fetch_weather(city)
    alerts = generate_alert(weather)

    return {
        "city": city,
        "weather": weather,
        "alerts": alerts
    }
