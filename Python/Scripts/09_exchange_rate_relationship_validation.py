import pandas as pd
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parents[2]
DATA_DIR = PROJECT_DIR / "Dataset" / "Original"
OUTPUT_DIR = PROJECT_DIR / "10_Outputs" / "CSV"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# Load Sales and Exchange Rates
sales = pd.read_csv(
    DATA_DIR / "Sales.csv",
    encoding="cp1252",
    dtype=str,
    keep_default_na=False
)

exchange_rates = pd.read_csv(
    DATA_DIR / "Exchange_Rates.csv",
    encoding="cp1252",
    dtype=str,
    keep_default_na=False
)

# Standardize date formats for comparison
sales["Match_Date"] = pd.to_datetime(
    sales["Order Date"].str.strip(),
    errors="coerce"
).dt.strftime("%Y-%m-%d")

exchange_rates["Match_Date"] = pd.to_datetime(
    exchange_rates["Date"].str.strip(),
    errors="coerce"
).dt.strftime("%Y-%m-%d")

# Standardize currency codes
sales["Match_Currency"] = sales["Currency Code"].str.strip().str.upper()
exchange_rates["Match_Currency"] = (
    exchange_rates["Currency"].str.strip().str.upper()
)

# Create composite keys: Date + Currency
sales_keys = list(zip(
    sales["Match_Date"],
    sales["Match_Currency"]
))

exchange_keys = list(zip(
    exchange_rates["Match_Date"],
    exchange_rates["Match_Currency"]
))

# Count duplicate keys in Exchange Rates
exchange_key_series = pd.Series(exchange_keys)

duplicate_rate_rows = exchange_key_series.duplicated(
    keep=False
).sum()

duplicate_rate_combinations = exchange_key_series.duplicated().sum()

# Create lookup set
exchange_key_set = set(exchange_keys)

# Validate Sales records
blank_date_count = sales["Order Date"].str.strip().eq("").sum()
invalid_date_count = sales["Match_Date"].isna().sum()

blank_currency_count = sales["Currency Code"].str.strip().eq("").sum()

unmatched_mask = [
    key not in exchange_key_set
    for key in sales_keys
]

unmatched_count = sum(unmatched_mask)

matched_count = len(sales) - unmatched_count

results = [{
    "Sales_Total_Records": len(sales),
    "Exchange_Rate_Total_Records": len(exchange_rates),
    "Blank_Sales_Dates": blank_date_count,
    "Invalid_Sales_Dates": invalid_date_count,
    "Blank_Sales_Currencies": blank_currency_count,
    "Matched_Records": matched_count,
    "Unmatched_Records": unmatched_count,
    "Duplicate_Exchange_Rate_Key_Rows": duplicate_rate_rows,
    "Duplicate_Exchange_Rate_Key_Combinations": duplicate_rate_combinations
}]

result_df = pd.DataFrame(results)

output_file = OUTPUT_DIR / "09_Exchange_Rate_Relationship_Validation.csv"

result_df.to_csv(
    output_file,
    index=False,
    encoding="utf-8-sig"
)

print("\n========== EXCHANGE RATE RELATIONSHIP VALIDATION ==========\n")
print(result_df.to_string(index=False))

print("\nReport saved:", output_file)










