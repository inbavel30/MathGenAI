import json

with open(
    "../datasets/raw/Omni-MATH/Omni-Math.jsonl",
    "r",
    encoding="utf-8"
) as f:

    first = json.loads(f.readline())

print("Keys:")
print(first.keys())

print("\nFirst Record:")
print(first)