import pandas as pd

# Load Dataset
df = pd.read_json(
    "../datasets/final/final_dataset.json"
)

print("=" * 60)
print("DATASET OVERVIEW")
print("=" * 60)

print("\nTotal Records:")
print(len(df))

print("\nColumns:")
print(df.columns.tolist())

print("\nData Types:")
print(df.dtypes)

# ------------------------------------------------
# Missing Values
# ------------------------------------------------

print("\n" + "=" * 60)
print("MISSING VALUES")
print("=" * 60)

print(df.isnull().sum())

# ------------------------------------------------
# Difficulty Distribution
# ------------------------------------------------

print("\n" + "=" * 60)
print("DIFFICULTY DISTRIBUTION")
print("=" * 60)

difficulty_counts = (
    df["difficulty"]
    .value_counts()
)

print(difficulty_counts)

# ------------------------------------------------
# Topic Distribution
# ------------------------------------------------

print("\n" + "=" * 60)
print("TOPIC DISTRIBUTION")
print("=" * 60)

topic_counts = (
    df["topic"]
    .value_counts()
)

print(topic_counts)

# ------------------------------------------------
# Top 20 Subtopics
# ------------------------------------------------

print("\n" + "=" * 60)
print("TOP 20 SUBTOPICS")
print("=" * 60)

subtopic_counts = (
    df["subtopic"]
    .value_counts()
    .head(20)
)

print(subtopic_counts)

# ------------------------------------------------
# Sample Records
# ------------------------------------------------

print("\n" + "=" * 60)
print("SAMPLE RECORDS")
print("=" * 60)

for i in range(3):

    print(f"\nRecord {i+1}")

    print("Topic:",
          df.iloc[i]["topic"])

    print("Subtopic:",
          df.iloc[i]["subtopic"])

    print("Difficulty:",
          df.iloc[i]["difficulty"])

    print("Problem:")
    print(df.iloc[i]["problem"][:300])

    print("\nAnswer:")
    print(df.iloc[i]["answer"])

    print("-" * 60)