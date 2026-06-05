DROP TABLE IF EXISTS stock_metrics;

CREATE TABLE stock_metrics AS
SELECT
    metrics.ticker,
    metrics.row_count,
    metrics.start_date,
    metrics.end_date,
    metrics.avg_daily_return,
    metrics.best_daily_return,
    metrics.worst_daily_return,
    metrics.volatility,
    metrics.avg_volume,
    metrics.max_volume,
    sp.close AS latest_close,
    sp.ma_7 AS latest_ma_7,
    sp.ma_30 AS latest_ma_30
FROM (
    SELECT
        ticker,
        COUNT(*) AS row_count,
        MIN(date) AS start_date,
        MAX(date) AS end_date,
        AVG(daily_return) AS avg_daily_return,
        MAX(daily_return) AS best_daily_return,
        MIN(daily_return) AS worst_daily_return,
        STDDEV(daily_return) AS volatility,
        AVG(volume) AS avg_volume,
        MAX(volume) AS max_volume
    FROM stock_prices
    GROUP BY ticker
) metrics
JOIN stock_prices sp
    ON metrics.ticker = sp.ticker
   AND metrics.end_date = sp.date
ORDER BY metrics.ticker;