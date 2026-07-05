# data_fetcher.py
# This file's only job is to download historical stock data from Yahoo Finance.
# It handles errors gracefully so one bad stock doesn't crash the whole program.

import yfinance as yf
import config

def fetch_stock_data(symbol):
    """
    Downloads historical price data for a given stock symbol.
    
    Input  : symbol → example "RELIANCE.NS"
    Output : a pandas DataFrame with price data, OR None if download failed
    """

    try:
        # yf.download goes to Yahoo Finance and fetches historical data.
        # symbol      = which stock to fetch
        # period      = how far back to go (comes from our config.py)
        # auto_adjust = automatically adjusts for stock splits and dividends
        # progress    = False means don't show a progress bar for each stock
        data = yf.download(
            symbol,
            period=config.DATA_PERIOD,
            auto_adjust=True,
            progress=False
        )

        # Sometimes Yahoo Finance returns empty data for invalid symbols.
        # We check if data is empty and handle it gracefully.
        if data.empty:
            print(f"  [WARNING] No data found for {symbol}. Skipping.")
            return None

        # Check if we have enough rows for our SMA calculation.
        # We need at least SMA_PERIOD + SLOPE_LOOKBACK number of rows.
        min_required = config.SMA_PERIOD + config.SLOPE_LOOKBACK
        if len(data) < min_required:
            print(f"  [WARNING] {symbol} has only {len(data)} days of data.")
            print(f"            Need at least {min_required} days. Skipping.")
            return None

        # If we reach here, data is valid. Return it.
        print(f"  [OK] {symbol} → {len(data)} days of data downloaded.")
        return data

    except Exception as e:
        # If ANY unexpected error occurs, we catch it here.
        # We print the error but DO NOT crash the program.
        # The program will simply skip this stock and move to the next one.
        print(f"  [ERROR] Could not download {symbol}. Reason: {e}")
        return None