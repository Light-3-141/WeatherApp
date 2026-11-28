from PySide6.QtWidgets import QHBoxLayout
from weatherApp.frontend.makeCard import make_card


def info_card_builder(layout) -> dict[str, list]:
    # --- Section 3 ---
    # layout
    section3_layout1 = QHBoxLayout()

    # wind speed
    wind_frame, wind_data, wind_data_discription = make_card("WIND SPEED", "wind")
    section3_layout1.addWidget(wind_frame)

    # humidity
    humidity_frame, humidity_data, humidity_data_bar = make_card("HUMIDITY", "droplet", bar=True)
    section3_layout1.addWidget(humidity_frame)

    # Uv index
    uv_index_frame, uv_index_data, uv_index_discription = make_card("UV INDEX", "sun")
    section3_layout1.addWidget(uv_index_frame)

    layout.addLayout(section3_layout1)

    # --- Section 3  part 2---

    # layout
    section3_layout2 = QHBoxLayout()

    # Pressure
    pressure_frame, pressure_label, pressure_description = make_card("PRESSURE", "gauge")
    section3_layout2.addWidget(pressure_frame)

    # humidity
    visibility_frame, visiblity_lable, visiblity_descripton = make_card("VISIBILITY", "eye")
    section3_layout2.addWidget(visibility_frame)

    # Uv index
    dew_point_frame, dew_point_label, dew_point_description = make_card("DEW POINT", "thermometer")
    section3_layout2.addWidget(dew_point_frame)

    layout.addLayout(section3_layout2)

    cards = {
        "wind": [wind_frame, wind_data, wind_data_discription],
        "humidity": [humidity_frame, humidity_data, humidity_data_bar],
        "uv_index": [uv_index_frame, uv_index_data, uv_index_discription],
        "pressure": [pressure_frame, pressure_label, pressure_description],
        "visibility": [visibility_frame, visiblity_lable, visiblity_descripton],
        "dew_point": [dew_point_frame, dew_point_label, dew_point_description]
    }
    return cards