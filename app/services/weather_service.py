import requests
from fastapi import HTTPException
from app.core.config import WEATHER_API_KEY

BASE_URL = "https://api.weatherapi.com/v1/current.json"


def fetch_weather(city: str):

    params = {
        "key": WEATHER_API_KEY,
        "q": city
    }

    response = requests.get(BASE_URL, params=params)

    if response.status_code != 200:
        raise HTTPException(status_code=400, detail=response.text)

    data = response.json()

    return {
        "temperature": data["current"]["temp_c"],
        "humidity": data["current"]["humidity"],
        "wind_kph": data["current"]["wind_kph"],
        "precip_mm": data["current"]["precip_mm"],
        "condition": data["current"]["condition"]["text"]
    }


def generate_alert(weather):

    alerts = []

    temp = weather["temperature"]
    humidity = weather["humidity"]
    wind = weather["wind_kph"]
    rain = weather["precip_mm"]

    if temp > 40:
        alerts.append({
            "type": "Heatwave",
            "severity": "High",
            "message": "Extreme heat may stress crops"
        })

    if rain > 10:
        alerts.append({
            "type": "Heavy Rain",
            "severity": "High",
            "message": "Avoid fertilizer or pesticide spraying"
        })

    if humidity > 85 and 20 <= temp <= 30:
        alerts.append({
            "type": "Fungal Disease Risk",
            "severity": "Medium",
            "message": "High humidity increases fungal disease risk"
        })

    if wind > 40:
        alerts.append({
            "type": "Storm Warning",
            "severity": "High",
            "message": "Strong winds may damage crops"
        })

    return alerts
