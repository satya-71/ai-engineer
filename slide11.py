import csv, json

with open("sample_records.csv", newline="") as f:
    rows = list(csv.DictReader(f))

with open("records.json", "w") as f:
    json.dump(rows, f, indent=2)