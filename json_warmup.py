import json

sample = {"user": "Will", "expenses": [12.5, 9.99, 21.0]}

# Write JSON
with open("warmup.json", "w") as f:
    json.dump(sample, f, indent=2)

# Read JSON
with open("warmup.json", "r") as f:
    loaded = json.load(f)

print("Loaded from file:", loaded)