from control.control import vehicle_control

def test_brake(): assert vehicle_control('STOP')=='Brake Applied'
