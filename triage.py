
def triage_level(heart_rate, oxygen, temperature):

    score = 0

    if heart_rate > 120:
        score += 2
    elif heart_rate > 100:
        score += 1

    if oxygen < 92:
        score += 2
    elif oxygen < 95:
        score += 1

    if temperature > 39:
        score += 2
    elif temperature > 37.5:
        score += 1

    if score <= 1:
        return "Green - Stable"
    elif score <= 3:
        return "Yellow - Monitor Condition"
    else:
        return "Red - Immediate Medical Attention Required"
