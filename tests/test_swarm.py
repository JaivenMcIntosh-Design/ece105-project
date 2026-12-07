"""Tests for pso/swarm.py. From the project folder, run:  pytest
Part 2 adds tests here."""
import numpy as np
import pytest
from pso import Swarm, Sphere, Booth, Rastrigin
from pso import Swarm, LinearInertiaSwarm, Sphere, Booth, Rastrigin


# given: the dunder methods
def test_len_and_repr():
    swarm = Swarm(Booth(), n_particles=12, seed=1)
    assert len(swarm) == 12
    assert repr(swarm).startswith("Swarm(Booth(dim=2), n_particles=12, t=0, best=")


# given: one step, and the shapes of the swarm's arrays
def test_one_step():
    swarm = Swarm(Booth(), n_particles=12, seed=1)
    swarm.step()
    assert swarm.X.shape == (12, 2)
    assert swarm.p_val.shape == (12,)
    assert swarm.t == 1
    assert len(swarm.history) == 2

def test_in_bounds():
    f = Rastrigin(3)
    swarm = Swarm(f, seed=0)
    for _ in range(50):
        swarm.step()
        assert np.all(swarm.X >= f.lower)
        assert np.all(swarm.X <= f.upper)
        assert np.all(swarm.V >= -swarm.v_max)
        assert np.all(swarm.V <= swarm.v_max)


def test_history_never_increases():
    swarm = Swarm(Rastrigin(3), seed=0)
    swarm.run(50)
    assert len(swarm.history) == 51
    for i in range(1, len(swarm.history)):
        assert swarm.history[i] <= swarm.history[i - 1]


def test_same_seed_same_result():
    s1 = Swarm(Rastrigin(3), seed=42)
    s2 = Swarm(Rastrigin(3), seed=42)
    s3 = Swarm(Rastrigin(3), seed=99)
    s1.run(20)
    s2.run(20)
    s3.run(20)
    assert s1.history == s2.history
    assert s1.history != s3.history


def test_finds_sphere_minimum():
    swarm = Swarm(Sphere(2), seed=1)
    x, value = swarm.run(100)
    assert value < 1e-8
    assert x == pytest.approx([0.0, 0.0], abs=1e-4)


# custom test 2: personal bests are never worse than current positions, and best() returns a copy
def test_personal_best_and_copy():
    swarm = Swarm(Rastrigin(2), seed=7)
    x, _ = swarm.run(10)
    x_before = x.copy()
    assert np.all(swarm.p_val <= swarm.f(swarm.X) + 1e-12)
    swarm.run(40)
    assert np.all(x == x_before)

def test_linear_inertia_schedule():
    swarm = LinearInertiaSwarm(Sphere(2), seed=1)
    assert isinstance(swarm, Swarm)
    assert swarm.inertia() == pytest.approx(0.9)
    swarm.run(100)
    assert swarm.inertia() == pytest.approx(0.65)
    swarm.run(100)
    assert swarm.inertia() == pytest.approx(0.4)
    swarm.run(50)
    assert swarm.inertia() == pytest.approx(0.4)


def test_linear_inertia_finds_sphere_minimum():
    swarm = LinearInertiaSwarm(Sphere(2), seed=1)
    x, value = swarm.run(200)
    assert value < 1e-8
    assert x == pytest.approx([0.0, 0.0], abs=1e-4)