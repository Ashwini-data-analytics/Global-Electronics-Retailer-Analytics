import pandas as pd
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parents[2]

DATA_DIR = PROJECT_DIR / "Dataset" / "Original"
OUTPUT_DIR = PROJECT_DIR / "10_Outputs" / "CSV"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# Load source files without modifying them
sales = pd.read_csv(
    DATA_DIR / "Sales.csv",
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

dictionary = pd.read_csv(
    DATA_DIR / "Data_Dictionary.csv",
    encoding="cp1252",
    dtype=str,
    keep_default_na=False
)

print("\n========== MISSING VALUE INVESTIGATION ==========\n")

# 1. Check official field definitions
important_fields = [
    "Delivery Date",
    "StoreKey",
    "Square Meters"
]

definitions = dictionary[
    dictionary["Field"].isin(important_fields)
]

print("1. DATA DICTIONARY DEFINITIONS")
print(definitions.to_string(index=False))

definitions.to_csv(
    OUTPUT_DIR / "03_Field_Definitions.csv",
    index=False,
    encoding="utf-8-sig"
)

# 2. Investigate Delivery Date by StoreKey
sales["Delivery_Date_Status"] = sales["Delivery Date"].apply(
    lambda value: "Missing" if value.strip() == "" else "Available"
)

store_analysis = (
    sales.groupby(["StoreKey", "Delivery_Date_Status"])
    .size()
    .unstack(fill_value=0)
    .reset_index()
)

for status in ["Missing", "Available"]:
    if status not in store_analysis.columns:
        store_analysis[status] = 0

store_analysis["Total_Rows"] = (
    store_analysis["Missing"] + store_analysis["Available"]
)

store_analysis["Missing_Percentage"] = (
    store_analysis["Missing"]
    / store_analysis["Total_Rows"] * 100
).round(2)

print("\n2. DELIVERY DATE STATUS BY STOREKEY")
print(store_analysis.to_string(index=False))

store_analysis.to_csv(
    OUTPUT_DIR / "03_Delivery_Date_By_StoreKey.csv",
    index=False,
    encoding="utf-8-sig"
)

# 3. Identify store with missing Square Meters
missing_area = stores[
    stores["Square Meters"].str.strip() == ""
]

print("\n3. STORES WITH MISSING SQUARE METERS")
print(missing_area.to_string(index=False))

missing_area.to_csv(
    OUTPUT_DIR / "03_Stores_Missing_Area.csv",
    index=False,
    encoding="utf-8-sig"
)

print("\nINVESTIGATION COMPLETED")
print("Three investigation reports saved.")