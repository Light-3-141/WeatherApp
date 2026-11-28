from PySide6.QtCore import Qt
from PySide6.QtGui import QFont
from PySide6.QtWidgets import QVBoxLayout, QFrame, QHBoxLayout, QLabel
from PySide6.QtSvgWidgets import QSvgWidget

card_style = "background-color:transparent;"

def current_car_builder(layout) -> tuple:
    # --- Frame for temperature ---
    frame = QFrame()
    frame_layout = QVBoxLayout(frame)

    # First section layout
    section_temp = QHBoxLayout()

    # Country info
    country = QLabel("---", font=QFont("Arial", 14, QFont.Bold))
    country.setAlignment(Qt.AlignmentFlag.AlignLeft)
    section_temp.addWidget(country)

    # Stretch
    section_temp.addStretch()

    # Weather
    weather = QSvgWidget("./assets/weather_icons/sun_weather.svg")
    weather.setFixedSize(24, 24)
    weather.setStyleSheet(card_style)
    section_temp.addWidget(weather, alignment=Qt.AlignmentFlag.AlignRight)

    # Temperature
    Temperature = QLabel("---", font=QFont("Arial", 14, QFont.Bold))
    Temperature.setAlignment(Qt.AlignmentFlag.AlignRight)
    Temperature.setStyleSheet("background-color: transparent;")
    section_temp.addWidget(Temperature)

    # adding layout
    frame_layout.addLayout(section_temp)

    # Separator
    separator = QFrame()
    separator.setStyleSheet("background-color: grey;")
    separator.setFrameShape(QFrame.HLine)
    separator.setFrameShadow(QFrame.Sunken)
    frame_layout.addWidget(separator)

    # --- temperature secrion 2 ---

    # seconde layout
    section_temp2 = QHBoxLayout()

    # Highest temp
    high_temp_lable = QLabel('<img src="./assets/thermometer_red.svg" width="16" height="16"> ---')
    section_temp2.addWidget(high_temp_lable)

    # Lowest Temp
    low_temp_lable = QLabel('<img src="./assets/thermometer_blue.svg" width="16" height="16"> ---')
    section_temp2.addWidget(low_temp_lable)

    # adding layout
    section_temp2.addStretch()
    frame_layout.addLayout(section_temp2)

    frame.setStyleSheet(card_style)

    layout.addWidget(frame)

    return country, Temperature, high_temp_lable, low_temp_lable, weather