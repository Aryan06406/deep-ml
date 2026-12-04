# --- cell 1 ---
import numpy as np
from sklearn.decomposition import PCA

class MyReducer:
    def __init__(self):
        self.n_components = 10
        self.pca = PCA(
            n_components=10,
            whiten=True,
            svd_solver="full"
        )

    def fit(self, X):
        X = np.asarray(X, dtype=np.float64)
        self.pca.fit(X)
        return self

    def transform(self, X):
        X = np.asarray(X, dtype=np.float64)
        return self.pca.transform(X)

    def fit_transform(self, X):
        return self.fit(X).transform(X)