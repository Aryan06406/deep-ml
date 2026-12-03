# --- cell 1 ---
import numpy as np

class MyReducer:

    def __init__(self):
        self.n_components = 10
        self.mean_ = None
        self.components_ = None

    def fit(self, X):
        X = np.asarray(X, dtype=np.float64)

        # Center the training data
        self.mean_ = np.mean(X, axis=0)
        X_centered = X - self.mean_

        # Compute SVD
        _, _, Vt = np.linalg.svd(
            X_centered,
            full_matrices=False
        )

        # Keep the top 10 principal components
        self.components_ = Vt[:self.n_components].T

        return self

    def transform(self, X):
        X = np.asarray(X, dtype=np.float64)

        # Center using training mean
        X_centered = X - self.mean_

        # Project onto principal components
        X_reduced = X_centered @ self.components_

        return X_reduced

    def fit_transform(self, X):
        return self.fit(X).transform(X)