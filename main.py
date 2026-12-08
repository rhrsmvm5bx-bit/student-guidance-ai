import json

with open("unified_metadata.json", "r", encoding="utf-8") as f:
    records = json.load(f)

for record in records:
    if record["type"] == "text":
        print("TEXT RECORD:")
        print(record)
        break

for record in records:
    if record["type"] != "text":
        print("\nNON-TEXT RECORD:")
        print(record)
        break