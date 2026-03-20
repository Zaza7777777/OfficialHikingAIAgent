import requests
import os
import time
from datetime import datetime


def get_coordinates(location_name: str) -> dict:

    try:
        response = requests.get(
            "https://nominatim.openstreetmap.org/search", #worked pretty well
            params={"q": location_name, "format": "json", "limit": 1},
            headers={"User-Agent": "HikePlanningAgent/1.0 (randomThingCauseIdontwannausemyPersonalEmailSir@gmail.com)"},
            timeout=10,
        )
        time.sleep(1)
        data = response.json()
        if data:
            return {
                "lat": float(data[0]["lat"]),
                "lon": float(data[0]["lon"]),
                "name": data[0]["display_name"],
            }
        return {"error": "Location not found"}
    except Exception as e:
        return {"error": str(e)}


#the tpes of weather code I wanna use

WEATHER_CODES = {
    0: "Clear sky",
    1: "Mainly clear",
    2: "Partly cloudy",
    3: "Overcast",
    51: "Light drizzle",
    61: "Slight rain",
    63: "Moderate rain",
    65: "Heavy rain",
    71: "Slight snow",
    73: "Moderate snow",
    75: "Heavy snow",
    95: "Thunderstorm",
    96: "Thunderstorm with hail",
}


def get_weather(latitude: float, longitude: float, days: int = 7) -> dict:

    try:
        response = requests.get(
            "https://api.open-meteo.com/v1/forecast",
            params={
                "latitude": latitude,
                "longitude": longitude,
                "daily": [
                    "temperature_2m_max",
                    "temperature_2m_min",
                    "precipitation_probability_max",
                    "windspeed_10m_max",
                    "weathercode",
                ],
                "timezone": "auto",
                "forecast_days": min(days, 7),
            },
            timeout=10,
        )
        data = response.json()
        daily = data["daily"]

        forecast = []
        for i in range(len(daily["time"])):
            t_max = daily["temperature_2m_max"][i]
            t_min = daily["temperature_2m_min"][i]
            t_range = round(t_max - t_min, 1)


            if t_range < 8:
                variability_label = "low"
            elif t_range < 15:
                variability_label = "moderate"
            elif t_range < 22:
                variability_label = "high"
            else:
                variability_label = "extreme"

            forecast.append(
                {
                    "date": daily["time"][i],
                    "temp_max": t_max,
                    "temp_min": t_min,
                    "temp_range": t_range,
                    "temp_variability": variability_label,
                    "rain_chance": daily["precipitation_probability_max"][i],
                    "wind_speed": daily["windspeed_10m_max"][i],
                    "description": WEATHER_CODES.get(daily["weathercode"][i], "Unknown"),
                }
            )

        return {"forecast": forecast}
    except Exception as e:
        return {"error": str(e)}


#creating the file here
def write_report(content: str, filename: str | None = None) -> dict:

    try:
        os.makedirs("reports", exist_ok=True)
        if filename is None:
            filename = f"hike_plan_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
        filepath = f"reports/{filename}"
        with open(filepath, "w") as f:
            f.write(content)
        return {"success": True, "filepath": filepath}
    except Exception as e:
        return {"error": str(e)}


# just need 3 over here
TOOL_MAP = {
    "get_coordinates": get_coordinates,
    "get_weather": get_weather,
    "write_report": write_report,
}