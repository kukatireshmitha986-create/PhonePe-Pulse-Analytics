
import pandas as pd
import os

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(BASE, "data", "processed")

files = [
    "aggregated_transaction",
    "aggregated_user",
    "map_transaction",
    "map_user",
    "top_transaction",
    "top_user"
]

data = {}

print("Loading PhonePe datasets...")

for name in files:
    data[name] = pd.read_csv(
        os.path.join(DATA, name + "_cleaned.csv")
    )

# ==========================================
# 1. CREATE STATE DIMENSION
# ==========================================

all_states = sorted(set(
    state
    for df in data.values()
    for state in df["states"].dropna()
))

dim_state = pd.DataFrame({
    "StateKey": range(1, len(all_states) + 1),
    "states": all_states
})

state_lookup = dict(
    zip(dim_state["states"], dim_state["StateKey"])
)

# ==========================================
# 2. CREATE DISTRICT DIMENSION
# ==========================================

district_frames = []

for name in ["map_transaction", "map_user",
             "top_transaction", "top_user"]:

    district_frames.append(
        data[name][["states", "district"]]
    )

dim_district = pd.concat(
    district_frames, ignore_index=True
).drop_duplicates()

dim_district = dim_district.sort_values(
    ["states", "district"]
).reset_index(drop=True)

dim_district.insert(
    0, "DistrictKey",
    range(1, len(dim_district) + 1)
)

# ==========================================
# 3. CREATE DATE DIMENSION
# ==========================================

periods = []

for df in data.values():
    periods.append(df[["year", "quarter"]])

dim_date = pd.concat(
    periods, ignore_index=True
).drop_duplicates()

dim_date = dim_date.sort_values(
    ["year", "quarter"]
).reset_index(drop=True)

dim_date["PeriodKey"] = (
    dim_date["year"] * 10 + dim_date["quarter"]
)

dim_date["year_quarter"] = (
    dim_date["year"].astype(str)
    + " Q"
    + dim_date["quarter"].astype(str)
)

dim_date = dim_date[
    ["PeriodKey", "year", "quarter", "year_quarter"]
]

# ==========================================
# 4. ADD KEYS TO ALL FACT TABLES
# ==========================================

for name, df in data.items():

    df["StateKey"] = df["states"].map(state_lookup)

    df["PeriodKey"] = (
        df["year"] * 10 + df["quarter"]
    )

    if "district" in df.columns:

        df = df.merge(
            dim_district,
            on=["states", "district"],
            how="left",
            validate="many_to_one"
        )

    data[name] = df

    output = os.path.join(
        DATA, name + "_model.csv"
    )

    df.to_csv(output, index=False)

    print("Created:", name + "_model.csv")

# ==========================================
# 5. SAVE DIMENSION TABLES
# ==========================================

dim_state.to_csv(
    os.path.join(DATA, "Dim_State.csv"),
    index=False
)

dim_district.to_csv(
    os.path.join(DATA, "Dim_District.csv"),
    index=False
)

dim_date.to_csv(
    os.path.join(DATA, "Dim_Date.csv"),
    index=False
)

print("\n" + "=" * 50)
print("POWER BI DATA MODEL CREATED SUCCESSFULLY!")
print("=" * 50)

print("Total states:", len(dim_state))
print("Total districts:", len(dim_district))
print("Total year-quarter periods:", len(dim_date))

print("\nAll model CSV files saved in:", DATA)
