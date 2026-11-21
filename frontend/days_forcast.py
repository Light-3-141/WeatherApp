from PySide6.QtCore import Qt
from PySide6.QtWidgets import QHBoxLayout, QVBoxLayout, QFrame, QLabel


def section5(layout):
    def forcast_build():
        card_frame = QFrame()
        card_frame.setStyleSheet("background-color: dark;")
        card_layout = QHBoxLayout(card_frame)

        # Text
        holder1 = QLabel("Holder1") # tmeporayr place holder
        card_layout.addWidget(holder1, alignment=Qt.AlignmentFlag.AlignLeft)

        # Weather Icon
        holder2 = QLabel("Holder2") # tmeporayr place holder
        card_layout.addWidget(holder2, alignment=Qt.AlignmentFlag.AlignRight)

        # low-high
        holder3 = QLabel("Holder3") # tmeporayr place holder
        card_layout.addWidget(holder3, alignment=Qt.AlignmentFlag.AlignRight)

        return card_frame

    forcast_frame = QFrame()
    forcast_frame.setStyleSheet("background-color: dark;")
    main_layout = QVBoxLayout(forcast_frame)
    forcast_label = QLabel("7-day forcast")
    main_layout.addWidget(forcast_label, alignment=Qt.AlignmentFlag.AlignLeft)

    for _ in range(7):
        main_layout.addWidget(forcast_build())

    layout.addWidget(forcast_frame)