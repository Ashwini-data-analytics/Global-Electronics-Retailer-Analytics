import pandas as pd
import requests
from sqlalchemy import create_engine,text
import os
from dotenv import load_dotenv
import logging


logging.basicConfig(
    filename="etl_pipeline.log",
    level=logging.INFO,
    format="%(asctime)s -%(levelname)s -%(message)s"
)


API_URL="https://api.frankfurter.dev/v1/latest"

BASE_CURRENCY="USD"


params ={
    "base": BASE_CURRENCY
}
def extract_api_data():
   logging.info("API extraction started!")
   try:
       response=requests.get(API_URL,params=params,timeout=30)
       response.raise_for_status()
       data=response.json()
       logging.info("API extraction successful!")
       logging.info("Total currencies extracted:%s",len(data["rates"]))
       return data
   except Exception as e:
       logging.error("API Extraction failed! :%s",e)
       raise

#transformation funtion
def transform_api_data(api_data):

    logging.info("Data Transformation Started")

    try:
        rates = api_data["rates"]

        rates_df = pd.DataFrame(
            list(rates.items()),
            columns=["currency", "exchange_rate"]
        )

        rates_df["base_currency"] = api_data["base"]

        rates_df["rate_date"] = pd.to_datetime(api_data["date"])

        logging.info("Data Transformation Successful")
        logging.info("Total transformed records: %s", len(rates_df))

        return rates_df

    except Exception as e:

        logging.error("Data Transformation Failed: %s", e)
        raise


#postgresql connection

load_dotenv()
DATABASE_URL=os.getenv("DATABASE_URL")
engine=create_engine(DATABASE_URL)
print("Database engine created!")

try:
    with engine.connect() as connection:
        print("PostgreSQL connection successful!")
except Exception as e:
    print("PostgreSQL connection failed!",e)


#load dta into postgresql
def load_data(rates_df):

    logging.info("Database Loading Started")

    try:
        existing_data=pd.read_sql(text("""SELECT currency FROM api_exchange_rates WHERE rate_date=:rate_date AND base_currency=:base_currency"""),
        con=engine,params={"rate_date":rates_df["rate_date"].iloc[0],"base_currency":rates_df["base_currency"].iloc[0]}
        )
        existing_currencies=existing_data["currency"].tolist()
        new_data=rates_df[~rates_df["currency"].isin(existing_currencies)]
        if new_data.empty:
            logging.info("No new records available!")
            print("No new records to load.")
            return
        with engine.begin() as connection:
            new_data.to_sql(name="api_exchange_rates",con=connection,index=False,if_exists="append")
        logging.info("database loading successful")
        logging.info("New records loaded: %s",len(new_data))
        print("new precords loaded:",len(new_data))
    except Exception as e:
        logging.error("Database Loading Failed: %s", e)
        raise




def main():
    logging.info("ETL Pipeline Started!")
    try:
        api_data=extract_api_data()
        rates_df=transform_api_data(api_data)
        load_data(rates_df)
        logging.info("ETL Pipeline Successful!")
        print("ETL Pipline completed successfully!")

    except Exception as e:
        logging.error("ETL Pipeline Failed: %s",e)
        print("ETL Pipeline Failed!:",e)

if __name__ == "__main__":
    main()