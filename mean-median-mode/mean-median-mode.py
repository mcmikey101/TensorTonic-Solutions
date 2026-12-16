from collections import Counter
import numpy as np

def mean_median_mode(x: list) -> dict:
    """
    Returns a dictionary with mean, median, and mode.
    """

    x = sorted(x)
    mean = sum(x) / len(x)
    if len(x) % 2 == 0:
        median = (x[len(x) // 2] + x[len(x) // 2 - 1]) / 2
    else:
        median = x[len(x) // 2]
    mode = Counter(x).most_common(n=1)[0][0]

    return {"mean": mean, "median": median, "mode": mode}