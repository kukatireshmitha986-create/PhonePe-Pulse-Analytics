
import pandas as pd
import os

folder = "data/processed"

files = [
    "aggregated_transaction_cleaned.csv",
    "aggregated_user_cleaned.csv",
    "map_transaction_cleaned.csv",
    "map_user_cleaned.csv",
    "top_transaction_cleaned.csv",
    "top_user_cleaned.csv"
]

print("=" * 60)
print("PHONEPE PULSE - DATASET INSPECTION")
print("=" * 60)

for file in files:

    path = os.path.join(folder, file)
    df = pd.read_csv(path)

    print("\nDATASET:", file)
    print("-" * 60)

    print("Rows:", len(df))
    print("Columns:", len(df.columns))

    print("\nColumn Names:")
    print(list(df.columns))

    print("\nData Types:")
    print(df.dtypes.to_string())

    print("\nSample Records:")
    print(df.head(2).to_string(index=False))

print("\n" + "=" * 60)
print("DATASET INSPECTION COMPLETED")
print("=" * 60)
