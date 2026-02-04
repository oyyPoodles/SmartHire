def normalize_score(score):
    if score is None:
        return 0
    try:
        score = float(score)
    except (ValueError, TypeError):
        return 0
    return max(0, min(100, score))
