from PySide6.QtWidgets import QFrame, QLabel, QHBoxLayout, QLineEdit, QPushButton, QApplication, QWidget
from PySide6.QtCore import Qt, Signal
import sys


class GetLocation(QLineEdit):
    location = Signal(str)

    def __init__(self):
        super().__init__()
        # --- initials ---
        self.setPlaceholderText("Enter location: ")
        self.returnPressed.connect(self._emit_location)

    def _emit_location(self):
        text = self.text().strip()
        if text:
            self.location.emit(text)

    def keyPressEvent(self, event):
        if event.key() == Qt.Key.Key_Return:
            self.location.emit(self.text())
        else:
            super().keyPressEvent(event)

def search_builder(layout) -> tuple:
    # --- Top Section ---

    # Section Layout
    section_frame = QFrame()
    section_layout = QHBoxLayout(section_frame)

    # App Lable
    app_label = QLabel("Light's weather")
    section_layout.addWidget(app_label)

    # Enter Location area
    location_edit = GetLocation()
    location_edit.setPlaceholderText("Enter location: ")
    section_layout.addWidget(location_edit)

    # Get Location button
    temp_button = QPushButton("°C")

    section_layout.addWidget(temp_button)

    layout.addWidget(section_frame)

    return location_edit, temp_button

if __name__ == '__main__':
    from PySide6.QtWidgets import QMainWindow, QVBoxLayout
    class Test(QMainWindow):
        def __init__(self):
            super().__init__()
            self.setWindowTitle("Weather App")
            self.centralwidget = QWidget()
            self.setCentralWidget(self.centralwidget)
            self.layout = QVBoxLayout(self.centralwidget)
            app_label , self.location_edit, location_button = search_builder(self.layout)

    app = QApplication(sys.argv)
    window = Test()
    window.show()
    sys.exit(app.exec())