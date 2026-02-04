def get_capability_level(score):
    if score >= 80:
        return "Strong"
    elif score >= 65:
        return "Trainable"
    return "Not ready"
