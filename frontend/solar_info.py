from PySide6.QtWidgets import QHBoxLayout, QFrame, QLabel

def solar_info(layout):
    def solar_info_card():
        sub_card = QFrame()
        sub_card.setStyleSheet("background-color: blue;")
        sub_card_layout = QHBoxLayout(sub_card)

        # Holder 1
        holder1 = QLabel("Solar Info(holder)")
        sub_card_layout.addWidget(holder1)

        # Holder 2
        holder2 = QLabel("Solar Info(holder2)")
        sub_card_layout.addWidget(holder2)
        return sub_card

    card = QFrame()
    card_layout = QHBoxLayout(card)

    for _ in range(2):
        card_layout.addWidget(solar_info_card())

    layout.addWidget(card)