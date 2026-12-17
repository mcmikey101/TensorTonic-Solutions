import numpy as np

def pearson_correlation(X: list) -> np.ndarray:
    """
    Returns the correlation matrix as a NumPy array.
    """
    X = np.asarray(X).T
    cov = np.cov(X)
    stds = np.sqrt(np.diag(cov))
    std_m = np.outer(stds, stds)
    return cov / std_m
