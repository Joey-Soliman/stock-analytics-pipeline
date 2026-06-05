import os
import pandas as pd
from sqlalchemy import create_engine

from config import get_database_url


OUTPUT_PATH = "data/tableau/stock_metrics.csv"


def export_stock_metrics() -> None:
    os.makedirs("data/tableau", exist_ok=True)

    engine = create_engine(get_database_url())

    query = """
        SELECT *
        FROM stock_metrics
        ORDER BY ticker;
    """

    stock_metrics = pd.read_sql(query, engine)
    stock_metrics.to_csv(OUTPUT_PATH, index=False)

    print(f"Exported stock_metrics to {OUTPUT_PATH}")
    print(f"Rows exported: {len(stock_metrics)}")


if __name__ == "__main__":
    export_stock_metrics()