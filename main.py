# main.py
# This is the MAIN file that runs the entire program.
# Run this file to process all Nifty 50 stocks.
# Usage: python main.py

from stocks import NIFTY_50_STOCKS
from data_fetcher import fetch_stock_data
from sma_calculator import calculate_sma
from direction_detector import detect_direction
from report_generator import save_results

def main():
    """
    Main function that processes all Nifty 50 stocks.
    Downloads data, calculates SMA, detects direction,
    and saves results to CSV files.
    """

    print("=" * 60)
    print("       NIFTY 50 SMA DIRECTION FILTER")
    print(f"       SMA Period: {__import__('config').SMA_PERIOD}")
    print("=" * 60)

    # Step 1 — Initialize 3 empty lists to collect results
    rising   = []
    falling  = []
    sideways = []

    # Step 2 — Track statistics
    total    = len(NIFTY_50_STOCKS)
    skipped  = 0

    # Step 3 — Process each stock one by one
    print(f"\nProcessing {total} stocks...\n")

    for i, symbol in enumerate(NIFTY_50_STOCKS, start=1):

        print(f"[{i}/{total}] {symbol}")

        # Step 3a — Download historical data
        data = fetch_stock_data(symbol)
        if data is None:
            skipped += 1
            continue

        # Step 3b — Calculate SMA
        sma = calculate_sma(data)
        if sma is None:
            skipped += 1
            continue

        # Step 3c — Detect direction
        direction = detect_direction(sma)
        if direction is None:
            skipped += 1
            continue

        # Step 3d — Add to correct list
        if direction == "Rising":
            rising.append(symbol)
        elif direction == "Falling":
            falling.append(symbol)
        else:
            sideways.append(symbol)

        print(f"  → {direction}")

    # Step 4 — Save results to CSV files
    print("\n" + "=" * 60)
    print("Saving results...")
    print("=" * 60)
    save_results(rising, falling, sideways)

    # Step 5 — Print final summary
    print("\n" + "=" * 60)
    print("FINAL SUMMARY")
    print("=" * 60)
    print(f"Total stocks processed : {total}")
    print(f"Successfully classified: {total - skipped}")
    print(f"Skipped (errors)       : {skipped}")
    print(f"Rising                 : {len(rising)}")
    print(f"Falling                : {len(falling)}")
    print(f"Sideways               : {len(sideways)}")
    print("=" * 60)
    print("\nDone! Check the output folder for CSV files.")

# This is the entry point of our program
# Only runs main() if this file is run directly
# Not when imported by another file
if __name__ == "__main__":
    main()