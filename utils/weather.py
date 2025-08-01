import requests
import os

def get_weather_advice(location, lang="English"):
    # Example: Use OpenWeatherMap API (fallback to offline)
    try:
        api_key = os.getenv("OPENWEATHER_API_KEY")
        if api_key:
            resp = requests.get(f"https://api.openweathermap.org/data/2.5/weather?q={location}&appid={api_key}&units=metric", timeout=10)
            if resp.ok:
                data = resp.json()
                temp = data['main']['temp']
                weather = data['weather'][0]['description']
                return f"Weather: {weather}, {temp}°C. Advice: Water crops early morning."
        # Fallback
        return "Weather data unavailable. Use local knowledge for irrigation."
    except Exception:
        return "Weather data unavailable. Use local knowledge for irrigation."
