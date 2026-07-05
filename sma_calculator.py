# sma_calculator.py
# This file's only job is to calculate SMA values from price data.
# It takes a DataFrame of prices and returns SMA values as a Series.

import config

def calculate_sma(data):
    """
    Calculates Simple Moving Average from historical price data.

    Input  : data → pandas DataFrame with price history
    Output : pandas Series of SMA values, OR None if calculation failed
    """

    try:
        # Step 1 — Extract only the 'Close' column from our DataFrame.
        # We only need closing prices to calculate SMA.
        # data["Close"] gives us just one column — a pandas Series.
        close_prices = data["Close"]

        # Step 2 — Flatten MultiIndex columns if present.
        # Newer versions of yfinance return columns with multiple levels.
        # squeeze() safely handles both cases — cleans if needed, 
        # does nothing if data is already clean.
        close_prices = close_prices.squeeze()


        # Step 3 — Calculate SMA using pandas rolling window.
        # .rolling(window) → creates a sliding window of N days
        # .mean()          → calculates average of each window
        # min_periods      → minimum days needed to calculate (same as window)
        sma = close_prices.rolling(
            window=config.SMA_PERIOD,
            min_periods=config.SMA_PERIOD
        ).mean()

        # Step 4 — Remove NaN values.
        # First (SMA_PERIOD - 1) rows will be NaN because we don't have
        # enough days yet to calculate the average.
        # dropna() removes these empty rows.
        sma = sma.dropna()

        # Step 5 — Check if we have enough SMA values for slope calculation.
        if len(sma) < config.SLOPE_LOOKBACK:
            print(f"  [WARNING] Not enough SMA values to detect direction.")
            return None

        # Step 6 — Return the clean SMA Series.
        return sma

    except Exception as e:
        print(f"  [ERROR] SMA calculation failed. Reason: {e}")
        return None