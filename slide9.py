def classify_spo2(spo2):
    if spo2 < 90:
        return "critical"
    elif spo2 < 94:
        return "warning"
    return "normal"

for value in [97, 92, 88]:
    print(value, classify_spo2(value))