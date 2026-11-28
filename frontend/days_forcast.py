from PySide6.QtCore import Qt
from PySide6.QtGui import QColor
from PySide6.QtWidgets import QHBoxLayout, QVBoxLayout, QFrame, QLabel, QProgressBar
from PySide6.QtSvgWidgets import QSvgWidget


def daily_card_builder(layout):
    def forcast_build():
        card_frame = QFrame()
        card_frame.setAttribute(Qt.WidgetAttribute.WA_StyledBackground, True)
        card_frame.setStyleSheet(f"background-color: rgba(80,80, 80, 80); border-radius: 15px;")
        card_layout = QHBoxLayout(card_frame)


        # Text
        day = QLabel("-") # temporary place holder
        day.setFixedWidth(100)
        day.setStyleSheet("background: transparent;")
        card_layout.addWidget(day, alignment=Qt.AlignmentFlag.AlignLeft)

        # Weather Icon
        card_layout.addStretch()
        weather = QSvgWidget('./assets/weather_icons/sun_weather.svg') # temporary place holder
        weather.setStyleSheet("padding: 5px; background: transparent;")
        weather.setFixedSize(24, 24)

        card_layout.addWidget(weather, alignment=Qt.AlignmentFlag.AlignHCenter)

        # lows and highs and bar
        temp_bar = QProgressBar()
        temp_bar.setValue(100)
        temp_bar.setTextVisible(False)
        temp_bar.setFixedHeight(10)
        # gradient
        temp_bar.setStyleSheet("QProgressBar::chunk {border: 0px; border-radius: 5px; background: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #47BDE7, stop:1 #F0BF30);} QProgressBar { border: 0px; border-radius: 5px;}")

        low_temp_label = QLabel("999°C")
        low_temp_label.setFixedWidth(40)
        low_temp_label.setStyleSheet("background: transparent;")

        high_temp_label = QLabel("999°C")
        high_temp_label.setFixedWidth(40)
        high_temp_label.setStyleSheet("background: transparent;")

        card_layout.addStretch()
        card_layout.addWidget(low_temp_label, alignment=Qt.AlignmentFlag.AlignRight)
        card_layout.addWidget(temp_bar, alignment=Qt.AlignmentFlag.AlignRight)
        card_layout.addWidget(high_temp_label, alignment=Qt.AlignmentFlag.AlignRight)


        card_widgets = [day, weather, temp_bar, low_temp_label, high_temp_label]

        return card_frame, card_widgets
    card_widget: list = list()
    forcast_frame = QFrame()
    forcast_frame.setStyleSheet("background-color: dark;")
    main_layout = QVBoxLayout(forcast_frame)
    forcast_label = QLabel("7-day forcast")
    main_layout.addWidget(forcast_label, alignment=Qt.AlignmentFlag.AlignLeft)

    for _ in range(7):
        card, card_widgets = forcast_build()
        main_layout.addWidget(card)
        card_widget.append(card_widgets)

    layout.addWidget(forcast_frame)
    return card_widget

if __name__ == "__main__":
    from PySide6.QtWidgets import QHBoxLayout, QMainWindow, QApplication, QWidget
    import sys

    class Main(QMainWindow):
        def __init__(self):
            super().__init__()
            self.widget = QWidget()
            self.setCentralWidget(self.widget)
            layout = QHBoxLayout(self.widget)
            daily_card_builder(layout)

    app = QApplication(sys.argv)
    window = Main()
    window.show()
    sys.exit(app.exec())
