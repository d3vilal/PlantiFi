"""
OpenWeatherMap integration with caching and error handling.
"""
import os
import requests
import time

CACHE = {}
CACHE_TTL = 600  # 10 minutes

def get_weather_advice(location, lang="English"):
    now = time.time()
    if location in CACHE and now - CACHE[location]["time"] < CACHE_TTL:
        return CACHE[location]["data"]
    api_key = os.getenv("OPENWEATHER_API_KEY")
    if not api_key:
        return "Weather data unavailable. Set OPENWEATHER_API_KEY."
    try:
        resp = requests.get(f"https://api.openweathermap.org/data/2.5/weather?q={location}&appid={api_key}&units=metric", timeout=10)
        if resp.ok:
            data = resp.json()
            temp = data['main']['temp']
            weather = data['weather'][0]['description']
            advice = f"Weather: {weather}, {temp}°C. Advice: Water crops early morning."
            CACHE[location] = {"data": advice, "time": now}
            return advice
        return "Weather data unavailable."
    except Exception:
        return "Weather data unavailable."
