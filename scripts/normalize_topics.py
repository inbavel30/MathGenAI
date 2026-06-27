import pandas as pd
from pathlib import Path

# -----------------------------
# Load Final Dataset
# -----------------------------

df = pd.read_json(
    "../datasets/final/final_dataset.json"
)

print("Before Normalization:", len(df))

print("\nCurrent Topic Distribution:")
print(df["topic"].value_counts())

# -----------------------------
# Remove Differential Geometry
# -----------------------------

df = df[
    df["topic"] != "Differential Geometry"
]

# -----------------------------
# Normalize Topics
# -----------------------------

topic_mapping = {
    "Techniques of Integration": "Integral Calculus",
    "Calculus": "Single Variable Calculus"
}

df["topic"] = (
    df["topic"]
    .replace(topic_mapping)
)

# -----------------------------
# Save New Dataset
# -----------------------------

Path("../datasets/final").mkdir(
    parents=True,
    exist_ok=True
)

df.to_json(
    "../datasets/final/final_dataset_v2.json",
    orient="records",
    indent=2,
    force_ascii=False
)

df.to_csv(
    "../datasets/final/final_dataset_v2.csv",
    index=False,
    encoding="utf-8"
)

# -----------------------------
# Summary
# -----------------------------

print("\nAfter Normalization:", len(df))

print("\nNew Topic Distribution:")
print(df["topic"].value_counts())

print("\nSaved:")
print("final_dataset_v2.json")
print("final_dataset_v2.csv")