from engine.normalizer import normalize_score

def calculate_capability_score(coding_score, scenario_score):
    coding = normalize_score(coding_score)
    scenario = normalize_score(scenario_score)
    return round((0.6 * coding) + (0.4 * scenario))
