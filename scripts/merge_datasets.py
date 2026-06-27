import pandas as pd
import json
import glob
from pathlib import Path

merged_data = []

# -------------------------
# DeepMath
# -------------------------

parquet_files = glob.glob(
    "../datasets/raw/DeepMath/*.parquet"
)

for file in parquet_files:
    df = pd.read_parquet(file)

    for _, row in df.iterrows():

        topic_parts = str(row["topic"]).split(" -> ")

        topic = (
            topic_parts[-2]
            if len(topic_parts) >= 2
            else ""
        )

        subtopic = (
            topic_parts[-1]
            if len(topic_parts) >= 1
            else ""
        )

        diff = float(row["difficulty"])

        if diff < 4:
            difficulty = "Easy"
        elif diff < 7:
            difficulty = "Medium"
        else:
            difficulty = "Hard"

        merged_data.append({
            "topic": topic,
            "subtopic": subtopic,
            "difficulty": difficulty,
            "problem": str(row["question"]),
            "solution": str(row["r1_solution_1"]),
            "answer": str(row["final_answer"])
        })

# -------------------------
# Omni-MATH
# -------------------------

with open(
    "../datasets/raw/Omni-MATH/Omni-Math.jsonl",
    "r",
    encoding="utf-8"
) as f:

    for line in f:

        item = json.loads(line)

        domain = item.get("domain", [])

        if len(domain) > 0:
            parts = domain[0].split(" -> ")
        else:
            parts = []

        topic = (
            parts[-2]
            if len(parts) >= 2
            else ""
        )

        subtopic = (
            parts[-1]
            if len(parts) >= 1
            else ""
        )

        diff = float(item["difficulty"])

        if diff < 4:
            difficulty = "Easy"
        elif diff < 7:
            difficulty = "Medium"
        else:
            difficulty = "Hard"

        merged_data.append({
            "topic": topic,
            "subtopic": subtopic,
            "difficulty": difficulty,
            "problem": item["problem"],
            "solution": item["solution"],
            "answer": item["answer"]
        })

# -------------------------
# Save
# -------------------------

Path("../datasets/processed").mkdir(
    parents=True,
    exist_ok=True
)

with open(
    "../datasets/processed/merged_dataset.json",
    "w",
    encoding="utf-8"
) as f:

    json.dump(
        merged_data,
        f,
        ensure_ascii=False,
        indent=2
    )

print("Total Records:", len(merged_data))
print("Saved merged_dataset.json")