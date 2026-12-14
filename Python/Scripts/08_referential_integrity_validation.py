import pandas as pd
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parents[2]
DATA_DIR = PROJECT_DIR / "Dataset" / "Original"
OUTPUT_DIR = PROJECT_DIR / "10_Outputs" / "CSV"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# Load source tables
sales = pd.read_csv(
    DATA_DIR / "Sales.csv",
    encoding="cp1252",
    dtype=str,
    keep_default_na=False
)

customers = pd.read_csv(
    DATA_DIR / "Customers.csv",
    encoding="cp1252",
    dtype=str,
    keep_default_na=False
)

products = pd.read_csv(
    DATA_DIR / "Products.csv",
    encoding="cp1252",
    dtype=str,
    keep_default_na=False
)

stores = pd.read_csv(
    DATA_DIR / "Stores.csv",
    encoding="cp1252",
    dtype=str,
    keep_default_na=False
)

# Define foreign key and master key relationships
relationships = [
    {
        "Source_File": "Sales.csv",
        "Foreign_Key": "CustomerKey",
        "Master_File": "Customers.csv",
        "Master_Key": "CustomerKey",
        "source_df": sales,
        "master_df": customers
    },
    {
        "Source_File": "Sales.csv",
        "Foreign_Key": "ProductKey",
        "Master_File": "Products.csv",
        "Master_Key": "ProductKey",
        "source_df": sales,
        "master_df": products
    },
    {
        "Source_File": "Sales.csv",
        "Foreign_Key": "StoreKey",
        "Master_File": "Stores.csv",
        "Master_Key": "StoreKey",
        "source_df": sales,
        "master_df": stores
    }
]

results = []

for relationship in relationships:

    source_df = relationship["source_df"]
    master_df = relationship["master_df"]

    foreign_key = relationship["Foreign_Key"]
    master_key = relationship["Master_Key"]

    source_values = source_df[foreign_key].str.strip()
    master_values = set(master_df[master_key].str.strip())

    missing_key_count = (source_values == "").sum()

    unmatched_mask = (
        (source_values != "") &
        (~source_values.isin(master_values))
    )

    unmatched_count = unmatched_mask.sum()

    results.append({
        "Source_File": relationship["Source_File"],
        "Foreign_Key": foreign_key,
        "Master_File": relationship["Master_File"],
        "Master_Key": master_key,
        "Total_Records": len(source_df),
        "Blank_Foreign_Keys": missing_key_count,
        "Unmatched_Records": unmatched_count,
        "Matched_Records": len(source_df) - missing_key_count - unmatched_count
    })

result_df = pd.DataFrame(results)

output_file = OUTPUT_DIR / "08_Referential_Integrity_Validation.csv"

result_df.to_csv(
    output_file,
    index=False,
    encoding="utf-8-sig"
)

print("\n========== REFERENTIAL INTEGRITY VALIDATION ==========\n")
print(result_df.to_string(index=False))

print("\nReport saved:", output_file)