"""
Agricultural market data API calls with error handling.
"""
import requests

def get_market_price(crop, location):
    # Placeholder: Replace with real API
    try:
        # Example: Dummy data
        return f"Market price for {crop} in {location}: ₹2000/quintal"
    except Exception:
        return "Market price data unavailable."
