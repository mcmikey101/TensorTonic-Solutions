import numpy as np

def matrix_normalization(matrix: list, axis=None, norm_type: str = "l2") -> np.ndarray:
    """
    Returns a NumPy array with the same shape as matrix.
    """
    m = np.asarray(matrix).copy()
    nm = np.zeros((m.shape[0], m.shape[1]))
    if norm_type == "l2":
        if axis == 1:
            norm = [sum([i ** 2 for i in r]) ** 0.5 for r in m]
            for r in range(m.shape[0]):
                for c in range(m.shape[1]):
                    if norm[r] == 0:
                        nm[r][c] = 0
                    else:
                        nm[r][c] = m[r][c] / norm[r]
        elif axis == 0:
            norm = [sum([i ** 2 for i in r]) ** 0.5 for r in m.T]
            for c in range(m.shape[1]):
                for r in range(m.shape[0]):
                    if norm[c] == 0:
                        nm[r][c] = 0
                    else:
                        nm[r][c] = m[r][c] / norm[c]
        else:
            norm = sum([sum([i ** 2 for i in x]) for x in m]) ** 0.5
            for r in range(m.shape[0]):
                for c in range(m.shape[1]):
                    if norm == 0:
                        nm[r][c] = 0
                    else:
                        nm[r][c] = m[r][c] / norm
    elif norm_type == "l1":
        if axis == 1:
            norm = [sum([abs(i) for i in r]) for r in m]
            for r in range(m.shape[0]):
                for c in range(m.shape[1]):
                    if norm[r] == 0:
                        nm[r][c] = 0
                    else:
                        nm[r][c] = m[r][c] / norm[r]
        elif axis == 0:
            norm = [sum([abs(i) for i in r]) for r in m.T]
            for c in range(m.shape[1]):
                for r in range(m.shape[0]):
                    if norm[c] == 0:
                        nm[r][c] = 0
                    else:
                        nm[r][c] = m[r][c] / norm[c]
        else:
            norm = sum([sum([abs(i) for i in x]) for x in m])
            for r in range(m.shape[0]):
                for c in range(m.shape[1]):
                    if norm == 0:
                        nm[r][c] = 0
                    nm[r][c] = m[r][c] / norm

    else:
        if axis == 1:
            norm = [max([abs(i) for i in r]) for r in m]
            for r in range(m.shape[0]):
                for c in range(m.shape[1]):
                    if norm[r] == 0:
                        nm[r][c] = 0
                    else:
                        nm[r][c] = m[r][c] / norm[r]
        elif axis == 0:
            norm = [max([abs(i) for i in r]) for r in m.T]
            for c in range(m.shape[1]):
                for r in range(m.shape[0]):
                    if norm[c] == 0:
                        nm[r][c] = 0
                    else:
                        nm[r][c] = m[r][c] / norm[c]
        else:
            norm = max([max([abs(i) for i in x]) for x in m])
            for r in range(m.shape[0]):
                for c in range(m.shape[1]):
                    if norm[r] == 0:
                        nm[r][c] = 0
                    else:
                        nm[r][c] = m[r][c] / norm

    return nm

            