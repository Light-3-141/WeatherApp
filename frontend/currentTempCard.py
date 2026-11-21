from PySide6.QtCore import Qt
from PySide6.QtGui import QFont
from PySide6.QtWidgets import QVBoxLayout, QFrame, QHBoxLayout, QLabel

location = "lahore"
card_style = "background-color:transparent;"

def section2(layout) -> tuple:
    # --- Frame for temperature ---
    frame = QFrame()
    frame_layout = QVBoxLayout(frame)

    # First section layout
    section_temp = QHBoxLayout()

    # Country info
    contry = QLabel(location, font=QFont("Arial", 14, QFont.Bold))
    contry.setAlignment(Qt.AlignmentFlag.AlignLeft)
    section_temp.addWidget(contry)

    # Temperature
    Temperature = QLabel("-", font=QFont("Arial", 14, QFont.Bold))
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
    high_temp_lable = QLabel('<img src="./assets/thermometer_red.svg" width="16" height="16">  (high)')
    section_temp2.addWidget(high_temp_lable)

    # Lowest Temp
    low_temp_lable = QLabel('<img src="./assets/thermometer_blue.svg" width="16" height="16">  (low)')
    section_temp2.addWidget(low_temp_lable)

    # adding layout
    section_temp2.addStretch()
    frame_layout.addLayout(section_temp2)

    frame.setStyleSheet(card_style)

    layout.addWidget(frame)

    return contry, Temperature, high_temp_lable, low_temp_lable