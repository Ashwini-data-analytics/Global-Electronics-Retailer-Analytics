import pandas as pd
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parents[2]
DATA_DIR = PROJECT_DIR / "Dataset" / "Original"

# Load Exchange Rates
rates = pd.read_csv(
    DATA_DIR / "Exchange_Rates.csv",
    encoding="cp1252",
    dtype=str,
    keep_default_na=False
)

# Load Sales
sales = pd.read_csv(
    DATA_DIR / "Sales.csv",
    encoding="cp1252",
    dtype=str,
    keep_default_na=False
)

# Clean relevant fields
rates["Currency"] = rates["Currency"].str.strip().str.upper()
rates["Exchange"] = pd.to_numeric(
    rates["Exchange"].str.strip(),
    errors="coerce"
)

sales["Currency Code"] = (
    sales["Currency Code"].str.strip().str.upper()
)

# 1. Exchange rate sample
print("\n========== EXCHANGE RATE SAMPLE ==========\n")
print(
    rates[["Date", "Currency", "Exchange"]]
    .head(15)
    .to_string(index=False)
)

# 2. Exchange rate range by currency
print("\n========== EXCHANGE RATE RANGE BY CURRENCY ==========\n")

rate_summary = (
    rates.groupby("Currency")["Exchange"]
    .agg(["count", "min", "max", "mean"])
    .reset_index()
)

print(rate_summary.to_string(index=False))

# 3. Currency usage in Sales
print("\n========== SALES CURRENCY DISTRIBUTION ==========\n")

currency_summary = (
    sales["Currency Code"]
    .value_counts(dropna=False)
    .rename_axis("Currency Code")
    .reset_index(name="Sales Records")
)

print(currency_summary.to_string(index=False))

# 4. Check whether Sales currencies exist in Exchange Rates
sales_currencies = set(sales["Currency Code"])
rate_currencies = set(rates["Currency"])

print("\n========== CURRENCY COVERAGE ==========\n")
print("Sales currencies:", sorted(sales_currencies))
print("Exchange Rate currencies:", sorted(rate_currencies))
print("Currencies missing from Exchange Rates:",
      sorted(sales_currencies - rate_currencies))