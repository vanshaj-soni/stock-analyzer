# report_generator.py
# This file's only job is to create CSV output files.
# It creates 3 CSV files: Rising.csv, Falling.csv, Sideways.csv
# Each file contains: Serial No, Stock Name, TradingView Link

import os
import csv
import config

def initialize_output_folder():
    """
    Creates output folder if it doesn't exist.
    This ensures program never crashes due to missing folder.
    """
    if not os.path.exists(config.OUTPUT_FOLDER):
        os.makedirs(config.OUTPUT_FOLDER)
        print(f"  [INFO] Created output folder: {config.OUTPUT_FOLDER}")

def generate_tradingview_link(symbol):
    """
    Generates TradingView chart link for a given stock symbol.

    Input  : symbol → "RELIANCE.NS"
    Output : "https://www.tradingview.com/chart/?symbol=NSE:RELIANCE"
    """
    # Remove ".NS" from symbol → "RELIANCE.NS" becomes "RELIANCE"
    clean_symbol = symbol.replace(".NS", "")

    # Build complete TradingView URL
    link = config.TRADINGVIEW_BASE_URL + clean_symbol

    return link

def save_results(rising, falling, sideways):
    """
    Saves 3 lists of stocks into 3 separate CSV files.

    Input  : rising   → list of Rising stock symbols
             falling  → list of Falling stock symbols
             sideways → list of Sideways stock symbols
    Output : 3 CSV files saved in output folder
    """

    # Make sure output folder exists before saving
    initialize_output_folder()

    # Save each category using our helper function
    _write_csv(config.RISING_FILE, rising)
    _write_csv(config.FALLING_FILE, falling)
    _write_csv(config.SIDEWAYS_FILE, sideways)

    # Print summary
    print(f"\n  [DONE] Results saved!")
    print(f"  Rising   → {len(rising)} stocks")
    print(f"  Falling  → {len(falling)} stocks")
    print(f"  Sideways → {len(sideways)} stocks")

def _write_csv(filename, stocks):
    """
    Writes one CSV file for a given category of stocks.

    Input  : filename → "Rising.csv"
             stocks   → list of stock symbols ["RELIANCE.NS", "TCS.NS"]
    Output : CSV file saved in output folder
    """

    # Build complete file path → "output/Rising.csv"
    filepath = os.path.join(config.OUTPUT_FOLDER, filename)

    # Open file for writing
    # newline='' prevents extra blank lines in CSV on Windows
    # encoding='utf-8' ensures special characters work correctly
    with open(filepath, 'w', newline='', encoding='utf-8') as csvfile:

        # Create CSV writer object
        writer = csv.writer(csvfile)

        # Write header row first
        writer.writerow(["Serial No", "Stock Name", "TradingView Link"])

        # Write one row per stock
        for index, symbol in enumerate(stocks, start=1):
            link = generate_tradingview_link(symbol)
            # Wrap link in Excel HYPERLINK formula
            # Makes link directly clickable in Excel
            excel_link = f'=HYPERLINK("{link}","Open Chart")'
            writer.writerow([index, symbol, excel_link])

    print(f"  [SAVED] {filepath} → {len(stocks)} stocks")