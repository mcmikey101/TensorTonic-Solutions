import numpy as np

def calculate_eigenvalues(matrix: list) -> np.ndarray:
    """
    Returns a sorted NumPy array of real eigenvalues.
    """

    A = np.asarray(matrix)
    eigvals = np.linalg.eigvals(A)
    return np.sort(eigvals)