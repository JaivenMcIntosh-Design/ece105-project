"""Tests for pso/functions.py. From the project folder, run:  pytest
(pyproject.toml tells pytest to look in tests/, and where to find pso.)
Part 2 adds tests here; so does Part 3a, for Ackley and Rosenbrock."""
import numpy as np
import pytest
from pso import Sphere, Booth, Rastrigin, Ackley, Rosenbrock


# given: values worked out by hand
def test_booth_by_hand():
    f = Booth()
    # at (0, 0): (0 + 0 - 7)^2 + (0 + 0 - 5)^2 = 49 + 25 = 74
    # at (1, 3): (1 + 6 - 7)^2 + (2 + 3 - 5)^2 = 0
    assert f([[0, 0], [1, 3]]) == pytest.approx([74, 0])


def test_sphere_by_hand():
    f = Sphere(dim=3)
    assert f([1, 2, 3]) == pytest.approx([14])     # one point: 1 + 4 + 9

def test_known_minimum():
    for f in [Sphere(3), Booth(), Rastrigin(4),Ackley(3), Rosenbrock(3)]:
        assert f(f.x_min) == pytest.approx([f.f_min])


def test_one_value_per_row():
    rng = np.random.default_rng(0)
    for f in [Sphere(3), Booth(), Rastrigin(4), Ackley(3), Rosenbrock(3)]:
        X = rng.uniform(f.lower, f.upper, size=(7, f.dim))
        vals = f(X)
        assert vals.shape == (7,)


# custom test 1: repr of each test function and wrong-dimension error
def test_repr_and_wrong_dim():
    assert repr(Sphere(3)) == "Sphere(dim=3)"
    assert repr(Booth()) == "Booth(dim=2)"
    assert repr(Rastrigin(4)) == "Rastrigin(dim=4)"
    with pytest.raises(ValueError):
        Booth()([1, 2, 3])

def test_ackley_by_hand():
    f = Ackley(dim=2)
    expected = 20 - 20 * np.exp(-0.2)
    assert f([[0, 0], [1, 1]]) == pytest.approx([0.0, expected])


def test_rosenbrock_by_hand():
    f = Rosenbrock(dim=2)
    assert f([[0, 0], [-1, 1], [2, 2], [1, 1]]) == pytest.approx([1.0, 4.0, 401.0, 0.0])