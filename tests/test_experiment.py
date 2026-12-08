"""Tests for pso/experiment.py."""
import numpy as np
import pytest
from pso import Swarm, LinearInertiaSwarm, Sphere, run_trials, summarize


def test_run_trials_shape_and_values():
    f = Sphere(2)
    H = run_trials(Swarm, f, [1, 2, 3], 50)
    assert H.shape == (3, 51)
    s1 = Swarm(f, seed=1)
    s1.run(50)
    assert H[0] == pytest.approx(s1.history)


def test_run_trials_accepts_subclass():
    H = run_trials(LinearInertiaSwarm, Sphere(2), [0, 1], 20)
    assert H.shape == (2, 21)


def test_summarize_by_hand():
    histories = [[5, 2, 1], [4, 4, 0.00003], [9, 3, 3]]
    stats = summarize(histories, f_min=0.0)
    assert set(stats.keys()) == {"mean", "median", "std", "success"}
    assert all(type(v) is float for v in stats.values())
    assert stats["mean"] == pytest.approx((1 + 0.00003 + 3) / 3)
    assert stats["median"] == pytest.approx(1.0)
    assert stats["std"] == pytest.approx(np.std([1.0, 0.00003, 3.0]))
    assert stats["success"] == pytest.approx(1 / 3)