from PySide6.QtCore import Qt
from PySide6.QtWidgets import QFrame, QVBoxLayout, QLabel, QScrollArea, QWidget, QHBoxLayout


def section4(layout_main) -> None:
    # Card making helper function
    def weather_card():
        # Card
        card = QFrame()
        card.setStyleSheet("border: 1px solid black; border-radius: 5px;")
        # layout
        layout = QVBoxLayout(card)

        # Place holders
        time_lable = QLabel("Time")
        weather_icon = QLabel("Weather Icon")  # Place holder
        temperature_lable = QLabel("Temperature")

        time_lable.setStyleSheet("background-color: transparent;")
        weather_icon.setStyleSheet("background-color: transparent;")
        temperature_lable.setStyleSheet("background-color: transparent;")

        # adding widgets
        layout.addWidget(time_lable)
        layout.addWidget(weather_icon)
        layout.addWidget(temperature_lable)
        return card

    # Main Frame
    main_card = QFrame()
    main_layout = QVBoxLayout(main_card)

    scroll_area = QScrollArea()
    scroll_area.setVerticalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
    scroll_area.setWidgetResizable(True)

    scroll_content = QWidget()
    cards_layout = QHBoxLayout(scroll_content)

    # making seperate cards
    for _ in range(24):
        cards_layout.addWidget(weather_card())

    scroll_area.setWidget(scroll_content)
    main_layout.addWidget(scroll_area)

    # fixing the size
    content = scroll_area.widget()
    scroll_area.setFixedHeight(scroll_area.widget().height())

    layout_main.addWidget(main_card)