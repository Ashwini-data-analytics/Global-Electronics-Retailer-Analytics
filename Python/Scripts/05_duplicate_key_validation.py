import pandas as pd
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parents[2]
DATA_DIR = PROJECT_DIR / "Dataset" / "Original"
OUTPUT_DIR = PROJECT_DIR / "10_Outputs" / "CSV"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

files = {
    "Customers.csv": ["CustomerKey"],
    "Products.csv": ["ProductKey"],
    "Stores.csv": ["StoreKey"],
    "Sales.csv": ["Order Number", "Line Item"]
}

results = []

for filename, key_columns in files.items():

    file_path = DATA_DIR / filename

    df = pd.read_csv(
        file_path,
        encoding="cp1252",
        dtype=str,
        keep_default_na=False
    )

    total_rows = len(df)

    duplicate_key_rows = df.duplicated(
        subset=key_columns,
        keep=False
    ).sum()

    duplicate_key_combinations = df.duplicated(
        subset=key_columns
    ).sum()

    results.append({
        "File": filename,
        "Key_Columns": ", ".join(key_columns),
        "Total_Rows": total_rows,
        "Duplicate_Key_Rows": duplicate_key_rows,
        "Duplicate_Key_Combinations": duplicate_key_combinations,
        "Unique_Key_Combinations": total_rows - duplicate_key_combinations
    })

result_df = pd.DataFrame(results)

output_file = OUTPUT_DIR / "05_Duplicate_Key_Validation.csv"

result_df.to_csv(
    output_file,
    index=False,
    encoding="utf-8-sig"
)

print("\n========== DUPLICATE KEY VALIDATION ==========\n")
print(result_df.to_string(index=False))

print("\nReport saved:", output_file)