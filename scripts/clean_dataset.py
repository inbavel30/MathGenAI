import json
import pandas as pd
from pathlib import Path

# -------------------------
# Load Calculus Dataset
# -------------------------

with open(
    "../datasets/processed/calculus_dataset.json",
    "r",
    encoding="utf-8"
) as f:
    data = json.load(f)

print("Before Cleaning:", len(data))

# -------------------------
# Convert to DataFrame
# -------------------------

df = pd.DataFrame(data)

# -------------------------
# Remove Missing Values
# -------------------------

df = df.dropna(
    subset=[
        "problem",
        "solution",
        "answer"
    ]
)

# -------------------------
# Remove Empty Strings
# -------------------------

df = df[
    (df["problem"].astype(str).str.strip() != "")
    &
    (df["solution"].astype(str).str.strip() != "")
    &
    (df["answer"].astype(str).str.strip() != "")
]

# -------------------------
# Remove Duplicate Questions
# -------------------------

df = df.drop_duplicates(
    subset=["problem"]
)

# -------------------------
# Remove Very Short Questions
# -------------------------

df = df[
    df["problem"].astype(str).str.len() >= 30
]

# -------------------------
# Keep Required Columns
# -------------------------

df = df[
    [
        "topic",
        "subtopic",
        "difficulty",
        "problem",
        "solution",
        "answer"
    ]
]

# -------------------------
# Create Final Folder
# -------------------------

Path("../datasets/final").mkdir(
    parents=True,
    exist_ok=True
)

# -------------------------
# Export JSON
# -------------------------

df.to_json(
    "../datasets/final/final_dataset.json",
    orient="records",
    force_ascii=False,
    indent=2
)

# -------------------------
# Export CSV
# -------------------------

df.to_csv(
    "../datasets/final/final_dataset.csv",
    index=False,
    encoding="utf-8"
)

# -------------------------
# Summary
# -------------------------

print("After Cleaning:", len(df))
print("Saved: final_dataset.json")
print("Saved: final_dataset.csv")