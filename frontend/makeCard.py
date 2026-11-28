from PySide6.QtCore import Qt
from PySide6.QtGui import QFont
from PySide6.QtSvgWidgets import QSvgWidget
from PySide6.QtWidgets import QFrame, QGridLayout, QLabel, QProgressBar
import json
from weatherApp.frontend.currentTempCard import card_style

with open('./settings.json') as json_file:
    settings = json.load(json_file)
card_style = settings["CARD_STYLE"]

def make_card(text, icon, data="-", discription="-", bar=False) -> tuple:
    frame = QFrame()
    frame.setStyleSheet(card_style)
    frame.setFixedSize(285, 134)

    layout = QGridLayout(frame)
    layout.setVerticalSpacing(2)  # small gap between % and bar

    # --- Frame Lable ---
    label = QLabel(text, font=QFont("Arial", 9, QFont.Bold))
    label.setStyleSheet("color: grey; background-color: transparent;")
    layout.addWidget(label, 0, 0, Qt.AlignLeft | Qt.AlignTop)

    # --- frame icon ---
    card_icon = QSvgWidget(f"./assets/{icon}.svg")
    card_icon.setFixedSize(24, 24)
    card_icon.setStyleSheet("background-color: transparent;")
    layout.addWidget(card_icon, 0, 1, Qt.AlignRight | Qt.AlignTop)

    layout.setRowStretch(1, 1)

    # --- frame's data ---
    data_label = QLabel(data, font=QFont("Arial", 20, QFont.Bold))
    layout.setVerticalSpacing(2)  # small gap between % and bar
    data_label.setStyleSheet("background-color: transparent; padding: 0; margin: 0;")
    data_label.setContentsMargins(0, 0, 0, 0)
    layout.addWidget(data_label, 2, 0, 1, 2, Qt.AlignLeft | Qt.AlignBottom)

    # --- bar ---
    if bar:
        data_bar = QProgressBar(value=0)
        data_bar.setTextVisible(False)
        data_bar.setFixedHeight(8)
        data_bar.setStyleSheet("""
                    QProgressBar { border: none; background-color: #1E293B; border-radius: 4px; }
                    QProgressBar::chunk { background-color: #3b82f6; border-radius: 4px; }
                """)
        layout.addWidget(data_bar, 3, 0, 1, 2)
        return frame, data_label, data_bar

    else:
        card_discription = QLabel(discription, font=QFont("Arial", 8, QFont.Bold))
        card_discription.setStyleSheet("color: grey; background-color: transparent;")
        layout.addWidget(card_discription, 3, 0, 1, 2)
        return frame, data_label, card_discription