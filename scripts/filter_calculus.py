import json
from pathlib import Path

CALCULUS_KEYWORDS = [
    "precalculus",
    "limits",
    "calculus",
    "differential",
    "derivative",
    "integration",
    "integral",
    "single variable",
    "differential equations"
]

with open(
    "../datasets/processed/merged_dataset.json",
    "r",
    encoding="utf-8"
) as f:
    data = json.load(f)

filtered = []

for item in data:

    text = (
        str(item.get("topic", "")) + " " +
        str(item.get("subtopic", ""))
    ).lower()

    if any(
        keyword in text
        for keyword in CALCULUS_KEYWORDS
    ):
        filtered.append(item)

Path("../datasets/processed").mkdir(
    exist_ok=True
)

with open(
    "../datasets/processed/calculus_dataset.json",
    "w",
    encoding="utf-8"
) as f:

    json.dump(
        filtered,
        f,
        ensure_ascii=False,
        indent=2
    )

print("Original Records:", len(data))
print("Calculus Records:", len(filtered))