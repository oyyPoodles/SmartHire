from engine.scorer import calculate_capability_score
from engine.bands import get_capability_level

def capability_engine(coding, scenario):
    score = calculate_capability_score(coding, scenario)
    level = get_capability_level(score)
    return {
        "capability_score": score,
        "capability_level": level
    }

if __name__ == "__main__":
    print(capability_engine(82, 72))
