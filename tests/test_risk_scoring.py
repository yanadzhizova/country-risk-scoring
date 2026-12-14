"""Checks for the risk-scoring functions.

Run from the project folder with:  python -m pytest tests
"""

import numpy as np

from src.risk_scoring import composite_score, correlation_matrix, cosine_similarity, standardise


def test_standardise_gives_mean_zero_and_spread_one():
    X = np.array([[1.0, 10.0], [2.0, 30.0], [3.0, 50.0]])
    Z = standardise(X)
    assert np.allclose(Z.mean(axis=0), 0)
    assert np.allclose(Z.std(axis=0, ddof=1), 1)


def test_composite_score_with_equal_weights_is_the_row_average():
    Z = np.array([[1.0, 3.0], [-1.0, 1.0]])
    assert np.allclose(composite_score(Z, np.ones(2)), [2.0, 0.0])


def test_correlation_matrix_matches_numpy():
    rng = np.random.default_rng(1)
    X = rng.normal(size=(100, 4))
    assert np.allclose(correlation_matrix(standardise(X)), np.corrcoef(X, rowvar=False))


def test_cosine_similarity_of_parallel_and_perpendicular_vectors():
    assert np.isclose(cosine_similarity(np.array([1.0, 2.0]), np.array([2.0, 4.0])), 1.0)
    assert np.isclose(cosine_similarity(np.array([1.0, 0.0]), np.array([0.0, 1.0])), 0.0)
