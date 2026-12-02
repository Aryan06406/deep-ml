import numpy as np

def low_rank_approximation(delta_W, r):
    U, s, Vt = np.linalg.svd(delta_W, full_matrices=False)

    U_r = U[:, :r]
    s_r = s[:r]
    Vt_r = Vt[:r, :]

    approx = U_r @ np.diag(s_r) @ Vt_r

    return approx.tolist()