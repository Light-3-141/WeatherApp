def get_description(
    uv_index: float,
    wind_speed: float,
    visibility_km: float,
    pressure_hpa: float,
    dew_point_c: float,
) -> tuple[str, str, str, str, str]:
    """Gets descriptions based on UV index, wind speed, visibility, pressure, and dew point."""
    if uv_index < 3:
        uv_description = "Low. Safe to go outside without protection."
    elif uv_index < 6:
        uv_description = "Moderate. Use sunscreen and sunglasses."
    elif uv_index < 8:
        uv_description = "High. Seek shade; use SPF 30+."
    elif uv_index < 11:
        uv_description = "Very High. Minimize midday sun; SPF 30+ is essential."
    else:
        uv_description = "Extreme. Avoid direct sun; unprotected skin burns fast."

    if wind_speed < 6:
        wind_description = "Air is still."
    elif wind_speed < 19:
        wind_description = "Gentle airflow."
    elif wind_speed < 38:
        wind_description = "Branches sway slightly."
    elif wind_speed < 61:
        wind_description = "Use caution outdoors."
    else:
        wind_description = "Gusty and disruptive."

    if visibility_km < 1:
        visibility_description = "Dense fog or haze; visibility is very poor."
    elif visibility_km < 4:
        visibility_description = "Mist or light haze; sightlines are reduced."
    elif visibility_km < 10:
        visibility_description = "Moderate visibility."
    else:
        visibility_description = "Clear visibility with unobstructed sightlines."

    if pressure_hpa < 1000:
        pressure_description = "Low pressure; unsettled or stormy weather possible."
    elif pressure_hpa <= 1020:
        pressure_description = "Normal atmospheric pressure; fairly steady conditions."
    else:
        pressure_description = "High pressure; calm and settled skies likely."

    if dew_point_c < 10:
        dew_point_description = "Dry, crisp air."
    elif dew_point_c < 16:
        dew_point_description = "Comfortable moisture level."
    elif dew_point_c < 21:
        dew_point_description = "Slightly humid; noticeable moisture in the air."
    else:
        dew_point_description = "Muggy and humid; air feels heavy."

    return (
        uv_description,
        wind_description,
        visibility_description,
        pressure_description,
        dew_point_description,
    )