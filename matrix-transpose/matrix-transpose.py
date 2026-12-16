import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    """
    Returns the transposed matrix as a NumPy array.
    """
    A = np.array(A)
    B = np.zeros((A.shape[1], A.shape[0]))

    for i in range(len(A)):
        for j in range(len(A[i])):
            B[j][i] = A[i][j]

    return B
