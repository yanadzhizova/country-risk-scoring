"""Fitting a line or a polynomial through data with the least-squares method.

Only NumPy vectors and matrices are used, so every step of the maths is
visible. NumPy's own np.polyfit is used in the notebook only to check the result.
"""

import numpy as np


def design_matrix(x: np.ndarray, degree: int) -> np.ndarray:
    """Build the design matrix A for a polynomial of the given degree.

    Row i is [1, x_i, x_i**2, ..., x_i**degree], so the model
    y = b0 + b1*x + ... + bd*x**d can be written as the matrix product A @ b.
    """
    x = np.asarray(x, dtype=float)
    return np.column_stack([x**power for power in range(degree + 1)])


def fit_normal_equations(A: np.ndarray, y: np.ndarray) -> np.ndarray:
    """Find the best coefficients b by solving the normal equations (A^T A) b = A^T y.

    np.linalg.solve solves the system directly, which is faster and more
    accurate than computing the inverse matrix first.
    """
    return np.linalg.solve(A.T @ A, A.T @ y)


def predict(A: np.ndarray, coefficients: np.ndarray) -> np.ndarray:
    """Return the model's predictions, the vector A @ b."""
    return A @ coefficients


def r_squared(y_true: np.ndarray, y_pred: np.ndarray) -> float:
    """Share of the variation in y that the model explains (0 = nothing, 1 = everything)."""
    residual_ss = np.sum((y_true - y_pred) ** 2)
    total_ss = np.sum((y_true - np.mean(y_true)) ** 2)
    return float(1 - residual_ss / total_ss)
