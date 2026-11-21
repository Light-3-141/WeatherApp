import requests

WEATHER_URL: str = "https://api.open-meteo.com/v1/forecast?"

# Retrived weather data
def get_weather_data(lat, long) -> dict:
    params: dict = {
        "latitude": lat,
        "longitude": long,
        "current": ["temperature_2m", "wind_speed_10m", "relative_humidity_2m"],
        "hourly": ["uv_index"],
        "daily": ["temperature_2m_min", "temperature_2m_max"],
        "timezone": "auto"
    }
    response = requests.get(WEATHER_URL, params=params)
    data = response.json()
    return data

# testing
if __name__ == "__main__":
    from get_location import get_location
    lat, long = get_location("lahore")
    data = get_weather_data(lat, long)
    print(data)