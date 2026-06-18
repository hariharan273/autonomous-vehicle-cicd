def make_decision(distance):
    if distance < 10:
        return 'STOP'
    elif distance < 30:
        return 'SLOW'
    return 'MOVE'
