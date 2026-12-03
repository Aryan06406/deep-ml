import numpy as np

def gaussian_random_projection(X, n_components, seed):
    X = np.asarray(X)

    rng = np.random.RandomState(seed)

    # Generate Gaussian random projection matrix
    projection_matrix = rng.standard_normal(
        size=(X.shape[1], n_components)
    )

    # Scale to preserve expected squared distances
    projection_matrix /= np.sqrt(n_components)

    # Project the data
    return X @ projection_matrix