from PySide6.QtSvgWidgets import QSvgWidget
from PySide6.QtGui import QFont, Qt, QColor
from PySide6.QtWidgets import QHBoxLayout, QFrame, QLabel, QVBoxLayout, QLabel

def solar_info(layout):
    def solar_info_card(Label: str, img: str, img_bg_color: str):
        sub_card = QFrame()
        sub_card.setStyleSheet("background-color: rgba(21, 14, 40, 200); border-radius: 10px;")
        sub_card_layout = QHBoxLayout(sub_card)

        font = QFont("Arial", 12)
        font.setBold(True)
        label_style = "background: transparent;"

        img = QSvgWidget(f'./assets/{img}.svg')
        img.setFixedSize(24, 24)
        img.setStyleSheet(f"background-color: {img_bg_color}; border-radius: 5px;")
        sub_card_layout.addWidget(img)

        # solar Label
        solar_label = QLabel(Label)
        solar_label.setFont(font)
        solar_label.setStyleSheet(label_style)
        sub_card_layout.addWidget(solar_label)

        time = QLabel("---")
        time.setFont(font)
        sub_card_layout.addWidget(time, alignment = Qt.AlignmentFlag.AlignRight)
        return sub_card, time

    card = QFrame()
    card_layout = QVBoxLayout(card)

    font = QFont("Arial", 12)
    font.setBold(True)
    solar_info_label = QLabel('<img src="./assets/sunrise.svg" width="24" height="24">Solar Detail')
    solar_info_label.setFont(font)
    card_layout.addWidget(solar_info_label)

    combine_sub_card_layout = QHBoxLayout()
    card_layout.addLayout(combine_sub_card_layout)

    sunrise_card, sunrise_time = solar_info_card("Sunrise", "sun", "rgba(255, 121, 0, 50)")
    sunset_card, sunset_time = solar_info_card("Sunset", "moon", "rgba(3, 0, 186, 50)")

    combine_sub_card_layout.addWidget(sunrise_card)
    combine_sub_card_layout.addWidget(sunset_card)

    layout.addWidget(card)
    return sunrise_time, sunset_time