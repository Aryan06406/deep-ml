import numpy as np

def suggest_rank(delta_W, energy_threshold):
    singular_values = np.linalg.svd(delta_W, compute_uv=False)

    # Calculate squared singular values (spectral energy)
    energy = singular_values ** 2
    total_energy = np.sum(energy)

    # Handle zero matrix
    if total_energy == 0:
        return 0

    # Calculate cumulative fraction of spectral energy
    cumulative_energy = np.cumsum(energy) / total_energy

    # Find the smallest rank meeting the threshold
    k = np.searchsorted(cumulative_energy, energy_threshold) + 1

    return int(k)