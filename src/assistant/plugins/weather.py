import os
import requests
from ..core import PluginBase


class WeatherPlugin(PluginBase):
    name = "weather"

    def handle(self, text: str, context: dict):
        lowered = text.lower()
        if "weather" not in lowered:
            return {"handled": False}

        key = os.getenv("OPENWEATHER_API_KEY")
        if not key:
            return {"handled": True, "response": "Weather plugin needs OPENWEATHER_API_KEY set."}

        # naive: look for city after 'in'
        city = "".join(part for part in lowered.split() if part.isalpha()) or "London"
        try:
            r = requests.get(
                "https://api.openweathermap.org/data/2.5/weather",
                params={"q": city, "appid": key, "units": "metric"},
                timeout=5,
            )
            r.raise_for_status()
            j = r.json()
            desc = j["weather"][0]["description"]
            temp = j["main"]["temp"]
            return {"handled": True, "response": f"Weather in {city.title()}: {desc}, {temp}°C."}
        except Exception as e:
            return {"handled": True, "response": f"Weather lookup failed: {e}"}
