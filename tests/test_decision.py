from decision.decision import make_decision

def test_stop(): assert make_decision(5)=='STOP'
def test_slow(): assert make_decision(20)=='SLOW'
def test_move(): assert make_decision(50)=='MOVE'
