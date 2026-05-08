records = [
    {"id": 1, "temp": 98.6},
    {"id": 2, "temp": 101.2},
]

fever_cases = [r for r in records if r["temp"] > 100]
ids = [r["id"] for r in fever_cases]


print(fever_cases)
print(ids)