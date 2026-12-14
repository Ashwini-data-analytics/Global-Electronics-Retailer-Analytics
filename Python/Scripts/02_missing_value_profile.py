import pandas as pd
from pathlib import Path

# Locate project directory
PROJECT_DIR = Path(__file__).resolve().parents[2]

# Define input and output folders
DATA_DIR = PROJECT_DIR / "Dataset" / "Original"
OUTPUT_DIR = PROJECT_DIR / "10_Outputs" / "CSV"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

files = [
    "Customers.csv",
    "Data_Dictionary.csv",
    "Exchange_Rates.csv",
    "Products.csv",
    "Sales.csv",
    "Stores.csv"
]

profile_results = []

print("\n========== MISSING VALUE PROFILE ==========\n")

for filename in files:

    file_path = DATA_DIR / filename

    if not file_path.exists():
        print(f"MISSING FILE: {filename}")
        continue

    # Read data without modifying the original file
    df = pd.read_csv(
        file_path,
        encoding="cp1252",
        dtype=str,
        keep_default_na=False
    )

    total_rows = len(df)

    print(f"\nFile: {filename}")
    print(f"Total Rows: {total_rows}")

    for column in df.columns:

        missing_count = df[column].map(
            lambda value: value.strip() == ""
        ).sum()

        missing_percentage = (
            round((missing_count / total_rows) * 100, 2)
            if total_rows > 0 else 0
        )

        print(
            f"{column}: "
            f"Missing = {missing_count}, "
            f"Percentage = {missing_percentage}%"
        )

        profile_results.append({
            "File_Name": filename,
            "Column_Name": column,
            "Total_Rows": total_rows,
            "Missing_Count": int(missing_count),
            "Missing_Percentage": missing_percentage
        })


# Export profiling report
if profile_results:

    output_file = (
        OUTPUT_DIR / "02_Column_Missing_Value_Profile.csv"
    )

    profile_df = pd.DataFrame(profile_results)

    profile_df.to_csv(
        output_file,
        index=False,
        encoding="utf-8-sig"
    )

    print("\nPROFILE COMPLETED")
    print(f"Report saved at: {output_file}")

else:
    print("\nNo files were successfully profiled.")