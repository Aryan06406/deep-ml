import numpy as np

def newton_schulz(M, num_iters, a, b, c):
    M = np.array(M, dtype=float)

    # Compute Frobenius norm
    norm = np.linalg.norm(M, ord='fro')

    # Handle zero matrix
    if norm == 0:
        return M.tolist()

    # Normalize the matrix
    X = M / norm

    # Newton-Schulz iterations
    for _ in range(num_iters):
        # Compute X @ X.T once
        XXT = X @ X.T

        # Reuse intermediate result
        XXTX = XXT @ X
        XXT2X = XXT @ XXTX

        # Apply polynomial update
        X = a * X + b * XXTX + c * XXT2X

    return X.tolist()