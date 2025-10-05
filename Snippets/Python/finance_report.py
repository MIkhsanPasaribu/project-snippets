# This code generate a simple financial summary report from price series
from typing import List, Dict
def simple_report(dates: List[str], prices: List[float]) -> Dict[str, float]:
    """
    Given parallel lists of dates and closing prices, and then return a summary dict
    containing the open, close, high, low, percent change, and average price.
    """
    if not dates or not prices or len(dates) != len(prices):
        raise ValueError("dates and prices must be non-empty and of the same length")
    open_price = prices[0]
    close_price = prices[-1]
    high_price = max(prices)
    low_price = min(prices)
    percent_change = ((close_price - open_price) / open_price) * 100 if open_price != 0 else 0.0
    average_price = sum(prices) / len(prices)
    return {
        "open": open_price,
        "close": close_price,
        "high": high_price,
        "low": low_price,
        "percent_change": percent_change,
        "average_price": average_price
    }

if __name__ == "__main__":
    dates = ["2025-10-05", "2025-10-06", "2025-10-07", "2025-10-08"]
    prices = [100.0, 102.5, 101.0, 105.0]
    report = simple_report(dates, prices)
    for key, value in report.items():
        print(f"{key}: {value}")