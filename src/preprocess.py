
import pandas as pd
import os

# ==========================================
# PHONEPE PULSE DATA PREPROCESSING
# ==========================================

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

RAW_DIR = os.path.join(BASE_DIR, "data", "raw")
OUTPUT_DIR = os.path.join(BASE_DIR, "data", "processed")
REPORT_DIR = os.path.join(BASE_DIR, "reports")

os.makedirs(OUTPUT_DIR, exist_ok=True)
os.makedirs(REPORT_DIR, exist_ok=True)

FILES = [
    "aggregated_transaction",
    "aggregated_user",
    "map_transaction",
    "map_user",
    "top_transaction",
    "top_user"
]

quality_report = []

print("=" * 55)
print("PHONEPE PULSE DATA PREPROCESSING")
print("=" * 55)

for file_name in FILES:

    input_path = os.path.join(RAW_DIR, file_name + ".csv")

    print(f"\nProcessing: {file_name}")

    try:
        # Read CSV
        df = pd.read_csv(input_path)

        original_rows = len(df)

        # Remove unnecessary index columns
        df = df.loc[
            :, ~df.columns.str.contains("^Unnamed", case=False)
        ]

        # Clean column names
        df.columns = (
            df.columns.str.strip()
            .str.lower()
            .str.replace(" ", "_")
        )

        # Clean text columns
        for col in df.select_dtypes(include=["object"]).columns:
            df[col] = df[col].str.strip()

        # Standardize state names
        if "states" in df.columns:

            df["states"] = (
                df["states"]
                .str.replace("-", " ", regex=False)
                .str.replace("_", " ", regex=False)
                .str.title()
            )

            df["states"] = df["states"].replace({
                "Andaman & Nicobar Islands":
                    "Andaman & Nicobar Islands",
                "Dadra & Nagar Haveli And Daman & Diu":
                    "Dadra And Nagar Haveli And Daman And Diu"
            })

        # Standardize district names
        if "district" in df.columns:

            df["district"] = (
                df["district"]
                .str.replace("-", " ", regex=False)
                .str.replace("_", " ", regex=False)
                .str.title()
            )

            df["district"] = (
                df["district"]
                .str.replace(" District", "", regex=False)
            )

        # Convert year and quarter into numeric values
        for col in ["year", "quarter"]:
            if col in df.columns:
                df[col] = pd.to_numeric(
                    df[col], errors="coerce"
                ).astype("Int64")

        # Create year-quarter field
        if "year" in df.columns and "quarter" in df.columns:
            df["year_quarter"] = (
                df["year"].astype(str)
                + " Q"
                + df["quarter"].astype(str)
            )

        # Remove exact duplicate rows
        duplicates = int(df.duplicated().sum())
        df = df.drop_duplicates()

        # Missing values report
        missing_values = int(df.isna().sum().sum())

        # Save processed CSV
        output_path = os.path.join(
            OUTPUT_DIR, file_name + "_cleaned.csv"
        )

        df.to_csv(output_path, index=False)

        # Store quality information
        quality_report.append({
            "Dataset": file_name,
            "Original Rows": original_rows,
            "Cleaned Rows": len(df),
            "Duplicates Removed": duplicates,
            "Missing Values": missing_values,
            "Columns": len(df.columns),
            "Status": "Completed"
        })

        print("Original rows:", original_rows)
        print("Cleaned rows:", len(df))
        print("Duplicates removed:", duplicates)
        print("Missing values:", missing_values)
        print("Saved:", output_path)

    except Exception as error:
        print("ERROR:", error)

        quality_report.append({
            "Dataset": file_name,
            "Status": "Failed: " + str(error)
        })

# ==========================================
# SAVE DATA QUALITY REPORT
# ==========================================

report_df = pd.DataFrame(quality_report)

report_path = os.path.join(
    REPORT_DIR, "Data_Quality_Report.xlsx"
)

report_df.to_excel(report_path, index=False)

print("\n" + "=" * 55)
print("PREPROCESSING COMPLETED")
print("=" * 55)

print(report_df.to_string(index=False))

print("\nProcessed files saved in:", OUTPUT_DIR)
print("Quality report saved in:", report_path)
