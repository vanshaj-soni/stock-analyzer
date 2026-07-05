# config.py
# This is the control panel of our entire project.
# Change settings HERE only — no need to touch other files.

# ─────────────────────────────────────────────
# SMA SETTINGS
# ─────────────────────────────────────────────

# The SMA period you want to use.
# To switch from 44 SMA to 200 SMA, just change this one number.
SMA_PERIOD = 44

# How many SMA values to look back when detecting direction.
# We will fit a straight line through this many recent SMA values.
# More days = smoother but slower to react.
# Fewer days = faster but noisier.
SLOPE_LOOKBACK = 10

# ─────────────────────────────────────────────
# DIRECTION DETECTION THRESHOLDS
# ─────────────────────────────────────────────

# This is the sensitivity control.
# The slope we calculate is a very small number (like 0.002 or -0.001).
# If the slope is BETWEEN -THRESHOLD and +THRESHOLD, we call it Sideways.
# If slope is ABOVE +THRESHOLD, we call it Rising.
# If slope is BELOW -THRESHOLD, we call it Falling.
# 
# Think of it like this:
#   A road tilted less than 0.5 degrees → flat road (Sideways)
#   A road tilted more than 0.5 degrees upward → uphill (Rising)
#   A road tilted more than 0.5 degrees downward → downhill (Falling)
#
# Start with 0.0002 — we can tune this later after seeing results.
SLOPE_THRESHOLD = 0.0002

# ─────────────────────────────────────────────
# DATA DOWNLOAD SETTINGS
# ─────────────────────────────────────────────

# How many days of historical data to download.
# We need at least SMA_PERIOD + SLOPE_LOOKBACK days to do our calculations.
# We download extra (300 days) to have a comfortable buffer.
# Even if some days are missing (holidays), we'll still have enough data.
DATA_PERIOD = "1y"

# ─────────────────────────────────────────────
# OUTPUT SETTINGS
# ─────────────────────────────────────────────

# The folder where our 3 CSV files will be saved.
OUTPUT_FOLDER = "output"

# Names of the 3 output files.
RISING_FILE = "Rising.csv"
FALLING_FILE = "Falling.csv"
SIDEWAYS_FILE = "Sideways.csv"

# ─────────────────────────────────────────────
# TRADINGVIEW LINK SETTINGS
# ─────────────────────────────────────────────

# TradingView uses a different format for Indian stocks.
# Format: https://www.tradingview.com/chart/?symbol=NSE:RELIANCE
# Notice: No ".NS" at the end — we strip that when building the link.
TRADINGVIEW_BASE_URL = "https://www.tradingview.com/chart/?symbol=NSE:"