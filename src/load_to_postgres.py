import pandas as pd
from sqlalchemy import create_engine

from config import get_database_url


INPUT_PATH = "data/processed/stocks_processed.csv"
TABLE_NAME = "stock_prices"


def load_to_postgres():
    engine = create_engine(get_database_url())

    df = pd.read_csv(INPUT_PATH)

    # Convert Date from CSV string to Python date so PostgreSQL stores it as DATE.
    df["date"] = pd.to_datetime(df["date"]).dt.date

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