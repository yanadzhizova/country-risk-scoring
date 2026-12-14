"""Building blocks for the country risk score.

Each country is a vector of indicator values. All countries together form a
matrix with one row per country and one column per indicator.
"""

import numpy as np


def standardise(X: np.ndarray) -> np.ndarray:
    """Turn every column into z-scores: z = (x - mean) / standard deviation.

    Afterwards every indicator has mean 0 and standard deviation 1, so
    indicators measured on different scales (0-100 and 0-1) can be added fairly.
    """
    X = np.asarray(X, dtype=float)
    return (X - X.mean(axis=0)) / X.std(axis=0, ddof=1)


def composite_score(Z: np.ndarray, weights: np.ndarray) -> np.ndarray:
    """Weighted sum of the indicators for every country: the matrix-vector product Z @ w.

    The weights are rescaled to add up to 1, so the score stays on the same
    scale as a single z-score.
    """
    weights = np.asarray(weights, dtype=float)
    return Z @ (weights / weights.sum())


def correlation_matrix(Z: np.ndarray) -> np.ndarray:
    """Correlation matrix of standardised data: C = Z^T Z / (n - 1)."""
    n = Z.shape[0]
    return Z.T @ Z / (n - 1)


def cosine_similarity(a: np.ndarray, b: np.ndarray) -> float:
    """cos(angle) = (a . b) / (|a| |b|): 1 = same direction, 0 = unrelated, -1 = opposite."""
    return float(a @ b / (np.linalg.norm(a) * np.linalg.norm(b)))
