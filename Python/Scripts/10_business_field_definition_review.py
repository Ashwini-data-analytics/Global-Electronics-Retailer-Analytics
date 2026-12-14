import pandas as pd
from pathlib import Path

# Project folders
PROJECT_DIR = Path(__file__).resolve().parents[2]
DATA_DIR = PROJECT_DIR / "Dataset" / "Original"
OUTPUT_DIR = PROJECT_DIR / "10_Outputs" / "CSV"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# Load Data Dictionary
dictionary = pd.read_csv(
    DATA_DIR / "Data_Dictionary.csv",
    encoding="cp1252",
    dtype=str,
    keep_default_na=False
)

# Clean column names
dictionary.columns = dictionary.columns.str.strip()

# Fields whose business definitions we need
important_fields = [
    "Order Number",
    "Line Item",
    "Order Date",
    "Delivery Date",
    "CustomerKey",
    "ProductKey",
    "StoreKey",
    "Quantity",
    "Currency Code",
    "Unit Price USD",
    "Unit Cost USD",
    "Date",
    "Currency",
    "Exchange"
]

# Select relevant definitions
review = dictionary[
    dictionary["Field"].str.strip().isin(important_fields)
].copy()

# Sort for easy review
review = review.sort_values(
    by=["Table", "Field"]
).reset_index(drop=True)

# Save report
output_file = (
    OUTPUT_DIR / "10_Critical_Business_Field_Definitions.csv"
)

review.to_csv(
    output_file,
    index=False,
    encoding="utf-8-sig"
)

# Display result
print("\n========== CRITICAL BUSINESS FIELD DEFINITIONS ==========\n")
print(review.to_string(index=False))

print("\nTotal definitions found:", len(review))
print("Report saved:", output_file)