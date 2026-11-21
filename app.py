from PySide6.QtCore import Qt
from PySide6.QtWidgets import QMainWindow, QWidget, QVBoxLayout, QScrollArea
from frontend.searchArea import section1
from frontend.currentTempCard import section2
from frontend.infoCards import section3
from frontend.hourly_forcast import section4
from frontend.days_forcast import section5
from frontend.solar_info import solar_info

class App(QMainWindow):
    def __init__(self):
        super().__init__()
        # --- app initials ---
        self.setWindowTitle("Weather")

        # --- layout and widget setup ---
        scroll_area = QScrollArea()
        scroll_area.setWidgetResizable(True)
        scroll_area.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        scroll_area.horizontalScrollBar().setEnabled(False)
        scroll_area.setVerticalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)

        self.widget = QWidget()
        self.setCentralWidget(scroll_area)
        self.layout = QVBoxLayout(self.widget)

        # --- build ---
        a, b, c = section1(self.layout)
        e, f, g, h = section2(self.layout)
        i = section3(self.layout)
        section4(self.layout)
        section5(self.layout)
        solar_info(self.layout)

        scroll_area.setWidget(self.widget)

        # Testing
        h_bar = scroll_area.horizontalScrollBar()
        content = scroll_area.widget()

        # print(h_bar)
        # print(h_bar.maximum() - h_bar.minimum())
        # print(h_bar.maximum())
        # print(h_bar.minimum())
        self.setFixedSize(content.width(), 600)
