import requests

GEOCODING_URL: str = "https://geocoding-api.open-meteo.com/v1/search?"

# Retrives lat and long based on location
def get_location(location :str,) -> tuple:
    params = {"name": location}
    req = requests.get(GEOCODING_URL, params=params)
    data = req.json()
    return data["results"][0]["latitude"], data["results"][0]["longitude"]

# Testing data
if __name__ == "__main__":
    location = input("Enter Location: ")
    lat, long = get_location(location)
    print(f"Latitude: {lat}", f"Longitude: {long}", sep=" | ")