import numpy as np

def cholesky_decomposition(A):
    A = np.array(A, dtype=float)
    n = A.shape[0]

    # Check symmetry
    if not np.allclose(A, A.T):
        return -1

    L = np.zeros((n, n))

    for i in range(n):
        for j in range(i + 1):
            s = sum(L[i, k] * L[j, k] for k in range(j))

            if i == j:
                value = A[i, i] - s

                if value <= 0:
                    return -1

                L[i, j] = np.sqrt(value)
            else:
                L[i, j] = (A[i, j] - s) / L[j, j]

    return L