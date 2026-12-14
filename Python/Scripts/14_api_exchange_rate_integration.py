from pathlib import Path
import pandas as pd
import requests

API_URL="https://api.frankfurter.dev/v1/2021-02-19"
BASE_CURRENCY="USD"
params ={
    "base": BASE_CURRENCY
}
response=requests.get(API_URL,params=params,timeout=30)
print(response.status_code)
response.raise_for_status()
data=response.json()

print("Base currency:",data["base"])

print("Date:",data["date"])
print("Exchange rates:",data["rates"])

rates_df=pd.DataFrame(list(data["rates"].items()),columns=["currency","exchange_rate"])
print("\n First 10 exchange rates:","\n",rates_df.head(10))
print("\n Dataframe shape:",rates_df.shape)
print("Total currency records:",len(rates_df))


rates_df["base_currency"]=data["base"]
rates_df["rate_date"]=data["date"]
rates_df[["rate_date","base_currency","currency","exchange_rate"]]

print("First 10 exchange rates:","\n",rates_df.head(10))
rates_df.info()
print("-----------------------")
rates_df["rate_date"]=pd.to_datetime(rates_df["rate_date"])
print("\n dataype of rates dataframe:","\n",rates_df["rate_date"].dtypes)
print(rates_df.isnull().sum())
print(rates_df.duplicated())
print((rates_df.nunique()) )
print(rates_df.describe())
rates_df.info()




PROJECT_DIR = Path(__file__).resolve().parents[2]

OUTPUT_DIR = PROJECT_DIR / "10_Outputs" / "CSV"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

CSV_FILE = OUTPUT_DIR / "API_Exchange_Rates_Historical_2021-02-19.csv"

rates_df.to_csv(CSV_FILE, index=False)

print("CSV Export Successful!")
print("Actual File Location:", CSV_FILE)
print("File Exists:", CSV_FILE.exists())