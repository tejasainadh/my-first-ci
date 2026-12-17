from charger import calculate_charging_current

def test_normal_temp():
    assert calculate_charging_current(45) == 400.0

def test_high_temp_derating():
    assert calculate_charging_current(80) == 200.0

def test_overtemp_shutdown():
    assert calculate_charging_current(95) == 0.0
