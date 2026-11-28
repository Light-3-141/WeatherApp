import requests

WEATHER_URL: str = "https://api.open-meteo.com/v1/forecast?"

# Retrived weather data
def get_weather_data(lat, long, unit="celsius") -> dict:
    params: dict = {
        "latitude": lat,
        "longitude": long,
        "current": ["temperature_2m", "wind_speed_10m", "relative_humidity_2m"],
        "hourly": ["weather_code", "temperature_2m", "uv_index", "pressure_msl", "visibility", "dew_point_2m"],
        "daily": ["weather_code", "temperature_2m_min", "temperature_2m_max", "sunrise", "sunset"],
        "timezone": "auto",
        "forecast_hours": 24,
        "temperature_unit": unit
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