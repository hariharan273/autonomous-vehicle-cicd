def vehicle_control(action):
    if action=='STOP':
        return 'Brake Applied'
    elif action=='SLOW':
        return 'Reduce Speed'
    return 'Maintain Speed'
