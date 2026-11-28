from PySide6.QtCore import Slot, QObject, Signal
from PySide6.QtSvgWidgets import QSvgWidget
from weatherApp.backend.day_finder import day_finder
from weatherApp.backend.get_location import get_location
from weatherApp.backend.fetch_data import get_weather_data
import json
import datetime

class Handler(QObject):
    ready_data = Signal(dict)

    def __init__(self):
        super().__init__()
        # --- initials ---
        self.location : str = str()
        self.lat : float = float()
        self.long : float = float()
        self.data : dict = dict()
        self.handled_data = dict()

    @Slot(str)
    def get_data(self, location: str, temp_unit: str = "celsius") -> None:
        """Recives and gets weather data"""
        self.location = location
        self.lat, self.long = get_location(self.location)
        self.data = get_weather_data(self.lat, self.long, unit=temp_unit)
        print(self.data)
        self.handle_data()
        self.ready_data.emit(self.handled_data)

    def seven_day_finder(self, week: list[str]) -> list[str]:
        week_normal_form: list[str] = []
        for date in week:
            week_normal_form.append(day_finder(date))

        return week_normal_form

    def time_handler(self, _sunrise, _sunset) -> tuple:
        sunset = datetime.datetime.fromisoformat(_sunset)
        sunrise = datetime.datetime.fromisoformat(_sunrise)

        # Handeled info
        sunrise = sunrise.strftime("%H:%M") + " AM"
        sunset = sunset.strftime("%H:%M")

        # return sunrise, sunset

        hr_12_fromat = sunset.split(":")
        hr_12_fromat[0] = str(int(hr_12_fromat[0]) - 12)
        sunset = f"{hr_12_fromat[0]}:{hr_12_fromat[1]} PM"

        return sunrise, sunset

    def hourly_handler(self, time: list) -> list:
        new_time: list[str] = []
        for hour in time:
            date = datetime.datetime.fromisoformat(hour)
            if date.strftime("%H") == datetime.datetime.now().strftime("%H"):
                new_time.append("Now")
            else:
                new_time.append(date.strftime("%H:%M"))

        print(new_time)
        return new_time

    def get_weather_icon_file(self, codes: list) -> list:
        icon_list: list = list()
        for code in codes:
            if code in (0, 1):
                icon_list.append("sun_weather.svg")
            if code == 2:
                icon_list.append("cloud-sun.svg")
            if code == 3:
                icon_list.append("cloud.svg")
            if code in (45, 48):
                icon_list.append("haze.svg")
            if code in (51, 53, 55, 56, 57, 61, 63, 65, 66, 67, 80, 81, 82):
                icon_list.append("cloud-rain.svg")
            if code in (71, 73, 75, 77, 85, 86):
                icon_list.append("cloud-snow.svg")
            if code in (95, 96, 99):
                icon_list.append("cloud-lightning.svg")
        return icon_list

    def unit_changer(self, button):
        if button.text() == "°C":
            button.setText("°F")
            self.get_data(location=self.location, temp_unit="fahrenheit")
        else:
            self.get_data(location=self.location)
            button.setText("°C")


    def handle_data(self):
        """Handles data and sends to data.json"""
        # --- Current data ----

            # Current Units
        current_temp_unit: str = self.data["current_units"]['temperature_2m']
        current_wind_speed_unit: str = self.data["current_units"]['wind_speed_10m']

            # Current Data
        current_temp: float = self.data["current"]["temperature_2m"]
        current_wind: float= self.data["current"]["wind_speed_10m"]
        current_relative_humidity: int = self.data["current"]["relative_humidity_2m"]

        # --- Hourly ----

            # Hourly time
        hourly_time: list[int] = self.data["hourly"]["time"]
        hourly_time = hourly_time[0:24]

        hourly_temp = self.data["hourly"]["temperature_2m"]

        hourly_weather_code = self.data["hourly"]["weather_code"]
        hourly_icon = self.get_weather_icon_file(hourly_weather_code)


        hourly_24 = self.hourly_handler(hourly_time)

        # --- daily ---

            # 7 day
        week : list[str] = self.data["daily"]["time"]
        day_temp_max : list[float] = self.data["daily"]["temperature_2m_max"]
        day_temp_min: list[float] = self.data["daily"]["temperature_2m_min"]

        daily_weather_code = self.data["daily"]["weather_code"]
        daily_icon = self.get_weather_icon_file(daily_weather_code)

        week_normal_form = self.seven_day_finder(week)

        # --- Extras ---

            # Uv Index
        uv_index: list[float] = self.data["hourly"]["uv_index"]
        uv_index = uv_index[0:24]

            # Pressure
        pressure = self.data["hourly"]["pressure_msl"][0]

            # visibilty
        visibility = self.data["hourly"]["visibility"][0] / 1000

            # dew Point
        dew_point = self.data["hourly"]["dew_point_2m"][0]

            # sunset and sunrise
        sunset: str = self.data["daily"]["sunset"][0]
        sunrise: str = self.data["daily"]["sunrise"][0]

        handled_sunrise, handled_sunset = self.time_handler(sunrise, sunset)

        self.handled_data = {
                "location": self.location,
                self.location: {
                    "current_units": [current_temp_unit, current_wind_speed_unit],
                    "current_data": [current_temp, current_wind, current_relative_humidity],
                    "daily_time": week,
                    "days": week_normal_form,
                    "daily_lows_heighs": [day_temp_max, day_temp_min],
                    "hourly_time": hourly_time,
                    "hourly_24": hourly_24,
                    "hourly_temp": hourly_temp,
                    "hourly_icon": hourly_icon,
                    "daily_icon":daily_icon,
                    "current_icon": hourly_icon[0],
                    "Extra": {"hourly_index": uv_index, "pressure": pressure, "visibility": visibility, "dew_point": dew_point, "sunset": handled_sunset, "sunrise": handled_sunrise},

            }
        }
        print(self.handled_data)
        # with open("data.json", "w", encoding="utf-8") as weather_out:
        #     json.dump(self.handled_data, weather_out, indent=4)

if __name__ == "__main__":
    location = "Australia"
    handler = Handler()
    handler.get_data(location)
