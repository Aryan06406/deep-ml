import numpy as np

def check_positive_definite(A):
    A = np.array(A, dtype=float)

    # Check symmetry
    is_symmetric = np.allclose(A, A.T)

    # Calculate eigenvalues
    eigenvalues = np.linalg.eigvals(A)

    # Take real parts and sort in ascending order
    eigenvalues = np.sort(eigenvalues.real)

    # Check positive definiteness
    is_positive = is_symmetric and np.all(eigenvalues > 1e-10)

    return {
        'is_positive_definite': bool(is_positive),
        'eigenvalues': np.round(eigenvalues, 4).tolist()
    }