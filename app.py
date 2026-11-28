from PySide6.QtCore import Qt, Slot, QThread
from PySide6.QtGui import QPainter, QGradient
from PySide6.QtWidgets import QMainWindow, QWidget, QVBoxLayout, QScrollArea

import ipinfo
from ipinfo import details

from frontend.searchArea import search_builder
from frontend.currentTempCard import current_car_builder
from frontend.infoCards import info_card_builder
from frontend.hourly_forcast import hourly_forcast_builder
from frontend.days_forcast import daily_card_builder
from frontend.solar_info import solar_info

from backend.handler import Handler
from backend.info_tips import get_description

import json

default: str = str()
# 1. Read the file
with open("settings.json", "r", encoding="utf-8") as file:
    json_data = json.load(file)

# 2. Check and update data
if json_data["is_default_location"] is False:
    location_handler = ipinfo.getHandler()
    details = location_handler.getDetails()
    default = details.city

    json_data["default_location"] = default
    json_data["is_default_location"] = True
    # Optional: set this to True if you don't want it to fetch IP again next time
    # json_data["is_default_location"] = True

    # 3. Write updated data back to the file
    with open("settings.json", "w", encoding="utf-8") as file:
        json.dump(json_data, file, indent=4)
else:
    default = json_data["default_location"]

class App(QMainWindow):
    def __init__(self):
        super().__init__()
        # --- app initials ---
        self.setWindowTitle("Weather")

            # Threading and handler
        self.worker_thread = QThread()
        self.handler = Handler()
        self.handler.moveToThread(self.worker_thread)
        self.worker_thread.start()
        self.handler.ready_data.connect(self.update_ui)

        # --- layout and widget setup ---
        self.scroll_area = QScrollArea()
        self.scroll_area.setStyleSheet("background-color: black;")
        self.scroll_area.setWidgetResizable(True)
        self.scroll_area.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        self.scroll_area.horizontalScrollBar().setEnabled(False)
        self.scroll_area.setVerticalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)

        self.widget = QWidget()
        self.setCentralWidget(self.scroll_area)
        self.layout = QVBoxLayout(self.widget)

        # --- build ---
        self.location_edit, self.unit_button = search_builder(self.layout)
        self.unit_button.clicked.connect(lambda x: self.handler.unit_changer(self.unit_button))

        self.country, self.current_temperature, self.daily_heigh_label, self.daily_low_label, self.current_icon = current_car_builder(self.layout)
        self.info_card = info_card_builder(self.layout)
        self.hourly_set = hourly_forcast_builder(self.layout)
        self.daily_cards = daily_card_builder(self.layout)
        self.sunrise_time, self.sunset_time = solar_info(self.layout)

        self.scroll_area.setWidget(self.widget)

        # Setting the size of window
        content = self.scroll_area.widget()
        self.setFixedSize(content.width(), 600)

        self.location_edit.location.connect(self.handler.get_data)
        self.handler.ready_data.connect(self.update_ui)
        self.handler.get_data(default)

    def paintEvent(self, event):
        painter = QPainter(self)
        grad = QGradient(QGradient.Preset.SolidStone)
        painter.fillRect(self.rect(), grad)


    def week(self, week_name, weather_icon):
        """sets the name of the days of the week and weahter icon"""
        for i in range(7):
            widget = self.daily_cards[i][0]
            widget.setText(week_name[i])
            icon = self.daily_cards[i][1]
            icon.load(f"./assets/weather_icons/{weather_icon[i]}")

    def week_high_low(self, low, high, unit):
        """set daily high and lows of week"""
        for i in range(7):
            widget_low = self.daily_cards[i][3]
            widget_low.setText(str(low[i]) + unit)

            widget_high = self.daily_cards[i][4]
            widget_high.setText(str(high[i]) + unit)

    def hourly_handler(self, hrs:list, hourly_temp: list, unit: str, icon: list):
        for i in range(24):
            self.hourly_set[i][0].setText(str(hrs[i]))
            self.hourly_set[i][1].load(f"./assets/weather_icons/{icon[i]}")
            self.hourly_set[i][2].setText(str(hourly_temp[i]) + unit)

    @Slot(dict)
    def update_ui(self, data: dict):
        """Updates the UI"""

        # Data
        location = data["location"]
        location_data = data[location]
        temp_unit = location_data["current_units"][0]

        wind_unit = location_data["current_units"][1]
        current_temp_data = (str(location_data["current_data"][0]) + temp_unit)
        daily_low = location_data["daily_lows_heighs"][0]
        daily_high = location_data["daily_lows_heighs"][1]

        # Info card Data
        wind_data  = str(location_data["current_data"][1]) + f" {wind_unit}"
        humidity_data = str(location_data["current_data"][2])
        uv_index_data = str(location_data["Extra"]["hourly_index"][1])

        pressure = str(location_data["Extra"]["pressure"]) + " hPa"
        visibility = str(location_data["Extra"]["visibility"]) + " Km"
        dew_point = str(location_data["Extra"]["dew_point"]) + temp_unit

        sunrise = location_data["Extra"]["sunrise"]
        sunset = location_data["Extra"]["sunset"]
        week_name = location_data["days"]

        # info Card Tip
        uv_tip, wind_tip, visibility_tip, pressure_tip, dew_point_tip = get_description(location_data["Extra"]["hourly_index"][1], location_data["current_data"][1], location_data["Extra"]["pressure"], location_data["Extra"]["visibility"], location_data["Extra"]["dew_point"])

        # hourly
        hourly = location_data["hourly_24"]
        hourly_temp = location_data["hourly_temp"]

        # Icon
        hourly_icon = location_data["hourly_icon"]
        daily_icon = location_data["daily_icon"]
        current_icon = location_data["current_icon"]


        # widgets
        wind_frame_data = self.info_card["wind"][1]
        humidity_frame_data = self.info_card["humidity"][1]
        uv_index_frame_data = self.info_card["uv_index"][1]

        pressure_frame_data = self.info_card["pressure"][1]
        visibility_frame_data = self.info_card["visibility"][1]
        dew_point_frame_data = self.info_card["dew_point"][1]

        humidity_bar = self.info_card["humidity"][2]

        # Updating
        self.country.setText(location.capitalize())
        self.current_temperature.setText(current_temp_data)
        self.daily_heigh_label.setText(f'<img src="./assets/thermometer_red.svg" width="16" height="16"> {str(daily_high[0]) + temp_unit}')
        self.daily_low_label.setText(f'<img src="./assets/thermometer_blue.svg" width="16" height="16"> {str(daily_low[0]) + temp_unit}')

        self.sunrise_time.setText(sunrise)
        self.sunset_time.setText(sunset)

        wind_frame_data.setText(wind_data)
        humidity_frame_data.setText(humidity_data + "%")
        uv_index_frame_data.setText(uv_index_data)

        pressure_frame_data.setText(pressure)
        visibility_frame_data.setText(visibility)
        dew_point_frame_data.setText(dew_point)

        self.info_card["wind"][2].setText(wind_tip)
        humidity_bar.setValue(int(humidity_data))
        self.info_card["uv_index"][2].setText(uv_tip)
        self.info_card["pressure"][2].setText(pressure_tip)
        self.info_card["visibility"][2].setText(visibility_tip)
        self.info_card["dew_point"][2].setText(dew_point_tip)

        # updating Icons
        self.week(week_name, daily_icon)
        self.week_high_low(daily_high, daily_low, temp_unit)
        self.hourly_handler(hourly, hourly_temp, temp_unit, hourly_icon)
        self.current_icon.load(f"./assets/weather_icons/{current_icon}")
