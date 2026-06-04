import yfinance as yf
import pandas as pd


TICKERS = [
    "NVDA", 
    "MSFT", 
    "GOOGL", 
    "META", 
    "AMD"
]

PERIOD = "1y"
OUTPUT_PATH = "data/raw/stocks.csv"


def extract_stock_data():
    """
    Download historical stock data from Yahoo Finance
    for selected tickers and save the results as a CSV.
    """

    all_data = []

    for ticker in TICKERS:
        try:
            df = yf.download(
                ticker,
                period=PERIOD,
                multi_level_index=False
                )

            if df.empty:
                raise ValueError(f"No data returned for {ticker}")
            
            # Preserve ticker information after combining datasets.
            df["Ticker"] = ticker
            all_data.append(df)

        except Exception as e:
            print(f"Failed to download {ticker}: {e}")
            continue
    
    if not all_data:
        raise RuntimeError("No stock data was downloaded.")
    
    stocks = pd.concat(all_data, ignore_index=False)
    stocks = stocks.reset_index()
    stocks.to_csv(OUTPUT_PATH, index=False)

    print(f"Saved {len(stocks)} rows to {OUTPUT_PATH}")


if __name__ == "__main__":
    extract_stock_data()