import numpy as np

def t_test_one_sample(x: list, mu0: float) -> float:
    """
    Returns the t-statistic as a float.
    """

    mean = np.mean(x)
    s = np.sqrt((1 / (len(x) - 1)) * sum([(i - mean) ** 2 for i in x]))
    t = (mean - mu0) / (s / np.sqrt(len(x)))
    return t