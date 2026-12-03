import numpy as np

def calculate_correlation_matrix(X, Y=None):
    X = np.asarray(X)

    if Y is None:
        return np.corrcoef(X, rowvar=False)

    Y = np.asarray(Y)

    return np.corrcoef(X.T, Y.T)[:X.shape[1], X.shape[1]:]