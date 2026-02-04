from main import capability_engine

def test_strong_candidate():
    result = capability_engine(90, 85)
    assert result["capability_level"] == "Strong"

def test_trainable_candidate():
    result = capability_engine(78, 72)
    assert result["capability_level"] == "Trainable"

def test_not_ready_candidate():
    result = capability_engine(40, 30)
    assert result["capability_level"] == "Not ready"
