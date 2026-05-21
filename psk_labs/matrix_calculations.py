"""Calculations for the joint probability matrix lab."""

import numpy as np


def validate_probability_matrix(probability_matrix, tolerance=1e-9):
    """Return True when a matrix is a valid probability distribution."""
    probability_matrix = np.asarray(probability_matrix, dtype=float)

    if probability_matrix.ndim != 2:
        return False

    probabilities_are_nonnegative = np.all(probability_matrix >= 0)
    probabilities_sum_to_one = np.isclose(
        np.sum(probability_matrix),
        1.0,
        atol=tolerance,
    )

    return bool(probabilities_are_nonnegative and probabilities_sum_to_one)


def marginal_distribution_x(probability_matrix):
    """Return row sums, the marginal distribution of X."""
    probability_matrix = np.asarray(probability_matrix, dtype=float)
    return np.sum(probability_matrix, axis=1)


def marginal_distribution_y(probability_matrix):
    """Return column sums, the marginal distribution of Y."""
    probability_matrix = np.asarray(probability_matrix, dtype=float)
    return np.sum(probability_matrix, axis=0)


def expected_value(values, probabilities):
    """Return expected value for a discrete random variable."""
    values = np.asarray(values, dtype=float)
    probabilities = np.asarray(probabilities, dtype=float)
    return float(np.sum(values * probabilities))


def expected_xy(x_values, y_values, probability_matrix):
    """Return E(XY) for a joint probability matrix."""
    x_values = np.asarray(x_values, dtype=float)
    y_values = np.asarray(y_values, dtype=float)
    probability_matrix = np.asarray(probability_matrix, dtype=float)

    x_grid = x_values[:, np.newaxis]
    y_grid = y_values[np.newaxis, :]

    return float(np.sum(x_grid * y_grid * probability_matrix))


def variance(values, probabilities):
    """Return variance for a discrete random variable."""
    values = np.asarray(values, dtype=float)
    probabilities = np.asarray(probabilities, dtype=float)

    mean = expected_value(values, probabilities)
    mean_of_square = expected_value(values**2, probabilities)

    return float(mean_of_square - mean**2)


def covariance(x_values, y_values, probability_matrix):
    """Return cov(X, Y)."""
    probability_matrix = np.asarray(probability_matrix, dtype=float)

    marginal_x = marginal_distribution_x(probability_matrix)
    marginal_y = marginal_distribution_y(probability_matrix)

    ex = expected_value(x_values, marginal_x)
    ey = expected_value(y_values, marginal_y)
    exy = expected_xy(x_values, y_values, probability_matrix)

    return float(exy - ex * ey)


def standard_deviation(variance_value):
    """Return the square root of variance."""
    return float(np.sqrt(variance_value))


def correlation(x_values, y_values, probability_matrix):
    """Return Pearson's rho(X, Y)."""
    probability_matrix = np.asarray(probability_matrix, dtype=float)

    marginal_x = marginal_distribution_x(probability_matrix)
    marginal_y = marginal_distribution_y(probability_matrix)

    var_x = variance(x_values, marginal_x)
    var_y = variance(y_values, marginal_y)
    std_x = standard_deviation(var_x)
    std_y = standard_deviation(var_y)

    if np.isclose(std_x * std_y, 0.0):
        raise ValueError("Nie mozna policzyc korelacji, gdy odchylenie standardowe wynosi 0.")

    return float(covariance(x_values, y_values, probability_matrix) / (std_x * std_y))


def are_independent(probability_matrix, tolerance=1e-9):
    """Return True when P(X, Y) equals P(X) * P(Y) for every pair."""
    probability_matrix = np.asarray(probability_matrix, dtype=float)
    marginal_x = marginal_distribution_x(probability_matrix)
    marginal_y = marginal_distribution_y(probability_matrix)

    product_distribution = np.outer(marginal_x, marginal_y)

    return bool(np.allclose(probability_matrix, product_distribution, atol=tolerance))


def are_linearly_dependent(rho, tolerance=1e-9):
    """Return True when |rho| equals 1 within tolerance."""
    return bool(np.isclose(abs(rho), 1.0, atol=tolerance))


def calculate_all(x_values, y_values, probability_matrix):
    """Return all matrix lab calculations in one dictionary."""
    probability_matrix = np.asarray(probability_matrix, dtype=float)

    marginal_x = marginal_distribution_x(probability_matrix)
    marginal_y = marginal_distribution_y(probability_matrix)

    ex = expected_value(x_values, marginal_x)
    ey = expected_value(y_values, marginal_y)
    exy = expected_xy(x_values, y_values, probability_matrix)
    cov_xy = covariance(x_values, y_values, probability_matrix)
    var_x = variance(x_values, marginal_x)
    var_y = variance(y_values, marginal_y)
    std_x = standard_deviation(var_x)
    std_y = standard_deviation(var_y)
    rho = correlation(x_values, y_values, probability_matrix)

    return {
        "marginal_x": marginal_x,
        "marginal_y": marginal_y,
        "E_X": ex,
        "E_Y": ey,
        "E_XY": exy,
        "cov_XY": cov_xy,
        "var_X": var_x,
        "var_Y": var_y,
        "std_X": std_x,
        "std_Y": std_y,
        "rho": rho,
        "independent": are_independent(probability_matrix),
        "linearly_dependent": are_linearly_dependent(rho),
    }
