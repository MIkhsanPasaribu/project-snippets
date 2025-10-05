# This code is to compute basic statistics for a list of numbers (mean, median, and standard deviation)
import math
from typing import List, Tuple

def mean_median_std(values: List[float]) -> Tuple[float, float, float]:
    """
    Return mean, median, and standard deviation (population) of a list of numbers
    """
    if not values:
        raise ValueError("values must not be empty")
    n = len(values)
    mean = sum(values) / n
    sorted_values = sorted(values)
    mid = n // 2
    if n % 2 == 1:
        median = sorted_values[mid]
    else:
        median = (sorted_values[mid - 1] + sorted_values[mid]) / 2
    variance = sum((x - mean) ** 2 for x in values) / n
    std_dev = math.sqrt(variance)
    return mean, median, std_dev

if __name__ == "__main__":
    data = [10.5, 12.3, 9.8, 11.0, 10.0]
    print(mean_median_std(data))  # This is an example usage