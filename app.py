from sensors.sensor import get_sensor_data
from decision.decision import make_decision
from control.control import vehicle_control

sensor=get_sensor_data(15)
decision=make_decision(sensor)
print(vehicle_control(decision))
