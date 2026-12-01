import numpy as np

def make_diagonal(x):
    n = len(x)
    result = np.zeros((n, n), dtype=x.dtype)
    for i in range(n):
        result[i, i] = x[i]
    return result