import numpy as np

def svd_2x2(A):
    A = np.array(A, dtype=float)

    # Compute A.T @ A
    ATA = A.T @ A

    # Eigenvalues and eigenvectors of A.T @ A
    eigenvalues, eigenvectors = np.linalg.eigh(ATA)

    # Sort eigenvalues in descending order
    idx = np.argsort(eigenvalues)[::-1]
    eigenvalues = eigenvalues[idx]
    V = eigenvectors[:, idx]

    # Singular values
    s = np.sqrt(np.maximum(eigenvalues, 0))

    # Compute U
    U = np.zeros((2, 2))
    tol = 1e-12

    for i in range(2):
        if s[i] > tol:
            U[:, i] = (A @ V[:, i]) / s[i]

    # Complete U to an orthogonal matrix if rank deficient
    if s[0] <= tol:
        U = np.eye(2)
    elif s[1] <= tol:
        U[:, 1] = [-U[1, 0], U[0, 0]]

    return U, s, V.T