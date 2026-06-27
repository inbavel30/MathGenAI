import pandas as pd

df = pd.read_parquet(
    "../datasets/raw/DeepMath/train-00000-of-00010.parquet"
)

print("Columns:")
print(df.columns.tolist())

print("\nFirst Record:")
print(df.iloc[0])