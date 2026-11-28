from PySide6.QtCore import Qt
from PySide6.QtWidgets import QFrame, QVBoxLayout, QLabel, QScrollArea, QWidget, QHBoxLayout
from PySide6.QtSvgWidgets import QSvgWidget


def hourly_forcast_builder(layout_main) -> list:
    # Card making helper function
    def weather_card():
        # Card
        card = QFrame()
        card.setStyleSheet("border: 1px solid black; border-radius: 5px;")
        # layout
        layout = QVBoxLayout(card)

        # Place holders
        time_lable = QLabel("-")
        weather_icon = QSvgWidget("./assets/weather_icons/sun_weather.svg")
        weather_icon.setFixedSize(24, 24)
        temperature_lable = QLabel("-")

        time_lable.setStyleSheet("background-color: transparent;")
        weather_icon.setStyleSheet("background-color: transparent;")
        temperature_lable.setStyleSheet("background-color: transparent;")

        # adding widgets
        layout.addWidget(time_lable, alignment=Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(weather_icon, alignment=Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(temperature_lable, alignment=Qt.AlignmentFlag.AlignCenter )

        return card, time_lable, weather_icon, temperature_lable

    # Main Frame
    main_card = QFrame()
    main_layout = QVBoxLayout(main_card)

    scroll_area = QScrollArea()
    scroll_area.setVerticalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
    scroll_area.setWidgetResizable(True)

    scroll_content = QWidget()
    cards_layout = QHBoxLayout(scroll_content)

    hourly_widget = []
    # making seperate cards
    for _ in range(24):
        card, time_label, weather_icon, temperature_lable = weather_card()
        cards_layout.addWidget(card)
        hourly_widget_set = [time_label, weather_icon, temperature_lable]
        hourly_widget.append(hourly_widget_set)

    scroll_area.setWidget(scroll_content)
    main_layout.addWidget(scroll_area)

    # fixing the size
    content = scroll_area.widget()
    scroll_area.setFixedHeight(200)

    layout_main.addWidget(main_card)
    return hourly_widget