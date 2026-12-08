"""Part 4: does a falling inertia weight help? Compare Swarm with
LinearInertiaSwarm on four test functions in 10 dimensions, 20 runs each.

Run it from the project folder:
    python compare.py
It prints a table, one row per function and swarm, and saves compare.png:
one panel per function, with both swarms' convergence on it.
"""
import matplotlib.pyplot as plt
from pso import (
    Swarm,
    LinearInertiaSwarm,
    Sphere,
    Rosenbrock,
    Rastrigin,
    Ackley,
    run_trials,
    summarize,
)
from pso.plots import plot_convergence

SEEDS = range(20)       # 20 runs per swarm per function
N_ITER = 200            # steps per run (LinearInertiaSwarm's t_max is 200 too)
DIM = 10                # coordinates per point

functions = [Sphere(DIM), Rosenbrock(DIM), Rastrigin(DIM), Ackley(DIM)]
swarms = [Swarm, LinearInertiaSwarm]

fig, axes = plt.subplots(2, 2, figsize=(11, 8))

print(f"{'function':<18} {'swarm':<20} {'mean':>10} {'median':>10} {'std':>10} {'success':>8}")
print("-" * 80)

for ax, f in zip(axes.ravel(), functions):
    for swarm_class in swarms:
        histories = run_trials(swarm_class, f, SEEDS, N_ITER)
        stats = summarize(histories, f.f_min)
        print(
            f"{repr(f):<18} {swarm_class.__name__:<20} "
            f"{stats['mean']:10.3e} {stats['median']:10.3e} "
            f"{stats['std']:10.3e} {stats['success']:7.0%}"
        )
        plot_convergence(ax, histories, f.f_min, label=swarm_class.__name__)
    ax.set_title(repr(f))
    ax.legend()

fig.suptitle(f"Swarm vs. LinearInertiaSwarm (dim={DIM}, {len(SEEDS)} runs, {N_ITER} steps)")
fig.tight_layout()
fig.savefig("compare.png", dpi=150, bbox_inches="tight")
plt.show()