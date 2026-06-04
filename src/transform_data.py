import pandas as pd


INPUT_PATH = "data/raw/stocks.csv"
OUTPUT_PATH = "data/processed/stocks_clean.csv"


def validate_raw_data(stocks):
    required_columns = [
        "Date",
        "Close",
        "High",
        "Low",
        "Open",
        "Volume",
        "Ticker"
    ]

    for col in required_columns:
        if col not in stocks.columns:
            raise ValueError(f"Missing required column: {col}")
        
    if stocks.empty:
        raise ValueError("Raw stock data is empty.")


def clean_data(stocks):
    stocks = stocks.drop_duplicates()

    stocks["Date"] = pd.to_datetime(stocks["Date"])

    stocks = stocks.sort_values(["Ticker", "Date"]).reset_index(drop=True)

    return stocks


def validate_processed_data(stocks):
    if stocks["Ticker"].isna().any():
        raise ValueError("Ticker column contains missing values.")

    if stocks["Date"].isna().any():
        raise ValueError("Date column contains missing values.")

    if stocks.duplicated(subset=["Date", "Ticker"]).any():
        raise ValueError("Duplicate Date/Ticker rows found.")

    required_columns = [
        "daily_return", "intraday_return", "ma_7", "ma_30"
    ]

    for col in required_columns:
        if col not in stocks.columns:
            raise ValueError(f"Missing processed column: {col}")


def transform_data():
    stocks = pd.read_csv(INPUT_PATH)

    validate_raw_data(stocks)
    stocks = clean_data(stocks)

    stocks["daily_return"] = (
        stocks.groupby("Ticker")["Close"].pct_change()
    )

    stocks["intraday_return"] = (
        stocks["Close"] - stocks["Open"]
    ) / stocks["Open"]

    stocks["ma_7"] = (
        stocks.groupby("Ticker")["Close"]
        .transform(lambda x: x.rolling(7).mean())
    )

    stocks["ma_30"] = (
        stocks.groupby("Ticker")["Close"]
        .transform(lambda x: x.rolling(30).mean())
    )

    validate_processed_data(stocks)

    stocks = stocks[
        [
            "Date",
            "Ticker",
            "Open",
            "High",
            "Low",
            "Close",
            "Volume",
            "daily_return",
            "intraday_return",
            "ma_7",
            "ma_30",
        ]
    ]

    stocks.to_csv(OUTPUT_PATH, index=False)

    print(f"Saved {len(stocks)} rows to {OUTPUT_PATH}")

    print(stocks.head())
    print(stocks.dtypes)
    print(stocks["Ticker"].value_counts())
    print(stocks[["Ticker", "Date", "Close", "daily_return", "ma_7", "ma_30"]].head(20))

if __name__ == "__main__":
    transform_data()