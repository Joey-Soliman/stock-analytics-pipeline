import os

import pandas as pd
from dotenv import load_dotenv
from sqlalchemy import create_engine


INPUT_PATH = "data/processed/stocks_processed.csv"
TABLE_NAME = "stock_prices"


def get_database_url():
    load_dotenv()

    user = os.getenv("DB_USER")
    password = os.getenv("DB_PASSWORD")
    host = os.getenv("DB_HOST")
    port = os.getenv("DB_PORT")
    database = os.getenv("DB_NAME")

    return f"postgresql+psycopg2://{user}:{password}@{host}:{port}/{database}"


def load_to_postgres():
    engine = create_engine(get_database_url())

    df = pd.read_csv(INPUT_PATH)

    # Convert Date from CSV string to Python date so PostgreSQL stores it as DATE.
    df["Date"] = pd.to_datetime(df["Date"]).dt.date

    # Replace table during development so reruns produce a clean load.
    df.to_sql(
        TABLE_NAME,
        engine,
        if_exists="replace",
        index=False,
    )

    print(f"Loaded {len(df)} rows into {TABLE_NAME}")

if __name__ == "__main__":
    load_to_postgres()