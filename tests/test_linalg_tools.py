"""Checks that the hand-written least-squares code gives correct answers.

Run from the project folder with:  python -m pytest tests
"""

import numpy as np

from src.linalg_tools import design_matrix, fit_normal_equations, r_squared


def test_design_matrix_shape_and_values():
    A = design_matrix(np.array([2.0, 3.0]), degree=2)
    assert A.shape == (2, 3)
    assert np.allclose(A, [[1, 2, 4], [1, 3, 9]])


def test_exact_line_is_recovered():
    # Points lying exactly on y = 1 + 2x must give coefficients [1, 2].
    x = np.array([0.0, 1.0, 2.0, 3.0])
    y = 1 + 2 * x
    assert np.allclose(fit_normal_equations(design_matrix(x, 1), y), [1, 2])


def test_matches_numpy_polyfit_on_noisy_data():
    rng = np.random.default_rng(0)
    x = rng.uniform(-2, 2, 50)
    y = 0.5 - x + 0.3 * x**2 + rng.normal(0, 0.1, 50)
    expected = np.polyfit(x, y, deg=2)[::-1]      # polyfit lists the highest power first
    assert np.allclose(fit_normal_equations(design_matrix(x, 2), y), expected)


def test_r_squared_of_perfect_fit_is_one():
    y = np.array([1.0, 2.0, 3.0])
    assert r_squared(y, y) == 1.0
