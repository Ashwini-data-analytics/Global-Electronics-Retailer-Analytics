import pandas as pd
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parents[2]
DATA_DIR = PROJECT_DIR / "Dataset" / "Original"
OUTPUT_DIR = PROJECT_DIR / "10_Outputs" / "CSV"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

validation_rules = {
    "Customers.csv": {
        "numeric": ["CustomerKey", "Age"],
        "dates": ["Birthday"]
    },
    "Products.csv": {
        "numeric": ["ProductKey", "Unit Cost USD", "Unit Price USD"],
        "dates": [""]
    },
    "Sales.csv": {
        "numeric": ["Order Number", "Line Item", "CustomerKey",
                    "StoreKey", "ProductKey", "Quantity"],
        "dates": ["Order Date", "Delivery Date"]
    },
    "Stores.csv": {
        "numeric": ["StoreKey", "Square Meters"],
        "dates": ["Open Date"]
    },
    "Exchange_Rates.csv": {
        "numeric": ["Exchange"],
        "dates": ["Date"]
    }
}

results = []

for filename, rules in validation_rules.items():

    df = pd.read_csv(
        DATA_DIR / filename,
        encoding="cp1252",
        dtype=str,
        keep_default_na=False
    )

    for column in rules["numeric"]:
        if column not in df.columns:
            continue

        values = df[column].str.strip()
        non_blank = values != ""

        # Handle USD currency-formatted columns
        if column in ["Unit Cost USD", "Unit Price USD"]:
            cleaned_values = (
                values
                .str.replace("$", "", regex=False)
                .str.replace(",", "", regex=False)
                .str.strip()
            )
        else:
            cleaned_values = values

        converted = pd.to_numeric(
            cleaned_values,
            errors="coerce"
        )

        invalid_count = (non_blank & converted.isna()).sum()

        results.append({
            "File": filename,
            "Column": column,
            "Check_Type": "Numeric",
            "Total_Rows": len(df),
            "Blank_Count": (~non_blank).sum(),
            "Invalid_Count": invalid_count
        })

    for column in rules["dates"]:
        if not column or column not in df.columns:
            continue

        values = df[column].str.strip()
        non_blank = values != ""

        converted = pd.to_datetime(
            values,
            errors="coerce"
        )

        invalid_count = (non_blank & converted.isna()).sum()

        results.append({
            "File": filename,
            "Column": column,
            "Check_Type": "Date",
            "Total_Rows": len(df),
            "Blank_Count": (~non_blank).sum(),
            "Invalid_Count": invalid_count
        })

result_df = pd.DataFrame(results)

output_file = OUTPUT_DIR / "06_Data_Type_Format_Validation.csv"

result_df.to_csv(
    output_file,
    index=False,
    encoding="utf-8-sig"
)

print("\n========== DATA TYPE & FORMAT VALIDATION ==========\n")
print(result_df.to_string(index=False))

print("\nReport saved:", output_file)

products = pd.read_csv(
    DATA_DIR / "Products.csv",
    encoding="cp1252",
    dtype=str,
    keep_default_na=False
)

