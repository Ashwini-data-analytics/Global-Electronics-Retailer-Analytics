import pandas as pd
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parents[2]
OUTPUT_DIR = PROJECT_DIR / "10_Outputs" / "CSV"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

classification_data = [
    {
        "File": "Sales.csv",
        "Column": "Delivery Date",
        "Missing_Count": 49719,
        "Missing_Percentage": 79.06,
        "Observed_Pattern": "All physical StoreKeys have missing dates; Online StoreKey 0 has available dates",
        "Classification": "Potentially Not Applicable",
        "Reason": "Pattern suggests physical-store transactions may not require a delivery date",
        "Action": "Confirm business rule; do not fill missing dates"
    },
    {
        "File": "Stores.csv",
        "Column": "Square Meters",
        "Missing_Count": 1,
        "Missing_Percentage": 1.49,
        "Observed_Pattern": "Missing value belongs to StoreKey 0 (Online)",
        "Classification": "Not Applicable - Based on observed record",
        "Reason": "Online store does not have a physical store footprint",
        "Action": "Keep blank; do not replace with zero"
    }
]

classification_df = pd.DataFrame(classification_data)

output_file = OUTPUT_DIR / "04_Missing_Value_Classification.csv"

classification_df.to_csv(
    output_file,
    index=False,
    encoding="utf-8-sig"
)

print("\n========== MISSING VALUE CLASSIFICATION ==========\n")
print(classification_df.to_string(index=False))

print("\nReport saved:", output_file)