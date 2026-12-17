def calculate_charging_current(temp_c: float) -> float:
    """Simple EV thermal derating rule."""
    if temp_c >= 90:
        return 0.0    # Emergency stop
    if temp_c >= 75:
        return 900.0  # 50% derating
    return 400.0      # Full power
