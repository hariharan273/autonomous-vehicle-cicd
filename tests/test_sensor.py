from sensors.sensor import get_sensor_data

def test_sensor():
    assert get_sensor_data(20)==20
