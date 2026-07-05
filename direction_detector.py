# direction_detector.py
# This file's only job is to detect SMA direction.
# It uses Linear Regression Slope for reliable direction detection.
# Returns "Rising", "Falling", or "Sideways"

import numpy as np
import config

def detect_direction(sma):
    """
    Detects the direction of SMA using Linear Regression Slope.

    Input  : sma → pandas Series of SMA values
    Output : string → "Rising", "Falling", or "Sideways"
             OR None if detection failed
    """

    try:
        # Step 1 — Extract last N SMA values for slope calculation.
        # We only look at the most recent SLOPE_LOOKBACK values.
        # This gives us the CURRENT direction — not historical.
        recent_sma = sma.tail(config.SLOPE_LOOKBACK).values

        # Step 2 — Create X axis values (0, 1, 2, 3... 9)
        # These represent time positions for our regression line.
        x = np.arange(len(recent_sma))

        # Step 3 — Calculate Linear Regression Slope using numpy.
        # np.polyfit fits a straight line through our SMA values.
        # degree=1 means straight line (not curve).
        # It returns [slope, intercept] of the best fit line.
        coefficients = np.polyfit(x, recent_sma, 1)
        slope = coefficients[0]

        # Step 4 — Normalize the slope.
        # Raw slope depends on stock price level.
        # A slope of 5 means different things for:
        # Stock at ₹100  → 5% change = huge move!
        # Stock at ₹5000 → 5% change = tiny move!
        # We divide by average SMA value to normalize.
        average_sma = np.mean(recent_sma)
        normalized_slope = slope / average_sma

        # Step 5 — Classify direction using threshold from config.
        # If normalized slope is above threshold  → Rising
        # If normalized slope is below -threshold → Falling
        # If normalized slope is between both     → Sideways
        if normalized_slope > config.SLOPE_THRESHOLD:
            return "Rising"
        elif normalized_slope < -config.SLOPE_THRESHOLD:
            return "Falling"
        else:
            return "Sideways"

    except Exception as e:
        print(f"  [ERROR] Direction detection failed. Reason: {e}")
        return None