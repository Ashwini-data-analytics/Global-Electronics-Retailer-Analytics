import pandas as pd
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parents[2]
DATA_DIR = PROJECT_DIR / "Dataset" / "Original"
OUTPUT_DIR = PROJECT_DIR / "10_Outputs" / "CSV"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

files = {
    "Products.csv": ["Unit Cost USD", "Unit Price USD"],
    "Sales.csv": ["Quantity"],
    "Stores.csv": ["Square Meters"],
    "Exchange_Rates.csv": ["Exchange"]
}

results = []

for filename, columns in files.items():

    df = pd.read_csv(
        DATA_DIR / filename,
        encoding="cp1252",
        dtype=str,
        keep_default_na=False
    )

    for column in columns:

        values = df[column].str.strip()

        # Remove USD formatting from product prices
        if column in ["Unit Cost USD", "Unit Price USD"]:
            values = (
                values
                .str.replace("$", "", regex=False)
                .str.replace(",", "", regex=False)
                .str.strip()
            )

        numeric_values = pd.to_numeric(
            values,
            errors="coerce"
        )

        blank_count = (values == "").sum()
        invalid_count = ((values != "") & numeric_values.isna()).sum()

        valid_numbers = numeric_values.dropna()

        negative_count = (valid_numbers < 0).sum()
        zero_count = (valid_numbers == 0).sum()

        if column == "Age":
            out_of_range_count = (
                (valid_numbers < 0) | (valid_numbers > 120)
            ).sum()

        else:
            out_of_range_count = 0

        results.append({
            "File": filename,
            "Column": column,
            "Total_Rows": len(df),
            "Blank_Count": blank_count,
            "Invalid_Count": invalid_count,
            "Negative_Count": negative_count,
            "Zero_Count": zero_count,
            "Out_Of_Range_Count": out_of_range_count
        })

result_df = pd.DataFrame(results)

output_file = OUTPUT_DIR / "07_Value_Range_Validation.csv"

result_df.to_csv(
    output_file,
    index=False,
    encoding="utf-8-sig"
)

print("\n========== VALUE RANGE VALIDATION ==========\n")
print(result_df.to_string(index=False))

print("\nReport saved:", output_file)