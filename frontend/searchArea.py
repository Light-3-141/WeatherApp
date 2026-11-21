from PySide6.QtWidgets import QFrame, QLabel, QHBoxLayout, QLineEdit, QPushButton, QApplication, QWidget
from PySide6.QtCore import Qt
import sys
    
def section1(layout) -> tuple:
    # --- Top Section ---

    # Section Layout
    section_frame = QFrame()
    section_layout = QHBoxLayout(section_frame)

    # App Lable
    app_label = QLabel("Light's weather")
    section_layout.addWidget(app_label)

    # Enter Location area
    location_edit = QLineEdit()
    location_edit.setPlaceholderText("Enter location: ")
    section_layout.addWidget(location_edit)

    # Get Location button
    location_button = QPushButton("Get Weather Data")
    location_button.clicked.connect(lambda x: print("Test"))
    section_layout.addWidget(location_button)

    layout.addWidget(section_frame)
    return app_label, location_edit, location_button

if __name__ == '__main__':
    from PySide6.QtWidgets import QMainWindow, QVBoxLayout
    class Test(QMainWindow):
        def __init__(self):
            super().__init__()
            self.setWindowTitle("Weather App")
            self.centralwidget = QWidget()
            self.setCentralWidget(self.centralwidget)
            self.layout = QVBoxLayout(self.centralwidget)
            app_label , self.location_edit, location_button = section1(self.layout)
        
        def keyPressEvent(self, event):
            if event.key() in  (Qt.Key.Key_Return, Qt.Key.Key_Enter):
                print(self.location_edit.text())
            else:
                super().keyPressEvent(event)


    app = QApplication(sys.argv)
    window = Test()
    window.show()
    sys.exit(app.exec())