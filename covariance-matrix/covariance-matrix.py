import numpy as np

def covariance_matrix(X):
    X = np.asarray(X)
    Xc = X - np.mean(X, axis=0)

    cov = Xc.T @ Xc / (Xc.shape[0] - 1)

    return cov