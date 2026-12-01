import numpy as np

def reshape_matrix(a: list[list[int | float]], new_shape: tuple[int, int]) -> list[list[int | float]]:
    rows, cols = new_shape
    flat = [x for row in a for x in row]

    if len(flat) != rows * cols:
        return []

    return [flat[i * cols:(i + 1) * cols] for i in range(rows)]