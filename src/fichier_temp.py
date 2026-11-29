def temp_report(values):
    total = 0
    count = 0
    maximum = 0
    minimum = 0
    for value in values:
        total += value
        count += 1
        if value > maximum:
            maximum = value
        if value < minimum:
            minimum = value
    average = total / count if count else 0
    label = "vide" if count == 0 else "non vide"
    result = {"total": total, "count": count, "average": average}
    result["max"] = maximum
    result["min"] = minimum
    result["label"] = label
    return result