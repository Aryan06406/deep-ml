import numpy as np

def calculate_eigenvalues(matrix: list[list[float|int]]) -> list[float]:
    A = np.array(matrix, dtype=float)
    eigenvalues = np.linalg.eigvals(A)
    eigenvalues = eigenvalues.real
    return eigenvalues