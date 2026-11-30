# Answers: Part 1 (reading the code) and Part 2's broken-on-purpose test

Your name: Jaiven McIntosh

Answer below each question, in your own words. Where a question asks you to quote code, copy the
line(s) from the file and give the file and line number, like `pso/swarm.py:60`. You may use an AI
tool to help you read the code (log it in `ai_log.md`), but check every claim against the code, and
run the code to check it.

## 1.1 The update rule (4 points)

In `Swarm.step`, the new velocity is the sum of three terms: **inertia** (keep moving), **cognitive**
(toward the particle's own best position), and **social** (toward the swarm's best position). Quote
the code for each term. What are the default values of `w`, `c1`, and `c2`? For `Rastrigin(dim=2)`,what is `v_max`, and what does it limit?
        w = 0.729
        c1 = 1.49445
        c2 = 1.49445
        Rastrigin (dim=2) = 2.048

    np.clip(self.V, -self.v_max, self.v_max) (pso/swarm.py:68) keeps every coordinate of every particle's velocity between -v_max and v_max, which limits the maximum step size a particle can take in any single coordinate per iteration.
## 1.2 Shapes and broadcasting (4 points)

For `swarm = Swarm(Rastrigin(dim=5), n_particles=30)`, give the shape of each of these inside `step`:
`self.X`, `self.V`, `r1`, `self.P`, `self.p_val`, `p_g`, `p_g - self.X`, `values`, `better`, and
`self.P[better]` (for the last one, say what its shape depends on). Then explain how `p_g - self.X`
works, though the two arrays have different shapes. Check your shapes by printing them.


self.X	(30, 5)	30 particles, 5 coordinates each
self.V	(30, 5)	Velocity per particle per coordinate
r1	(30, 5)	Matches self.X.shape
self.P	(30, 5)	Personal best position per particle
self.p_val	(30,)	One objective value per particle
p_g	(5,)	Single row self.P[self.g]
p_g - self.X	(30, 5)	Broadcasted subtraction
values	(30,)	Objective value for each particle's new position
better	(30,)	Boolean array (True where values < self.p_val)
self.P[better]	(k, 5)	Depends on k = better.sum(), the number of particles that beat their personal best on that step

p_g has shape (5,) and self.x has shape (30,5).
Munpy broadcase shapes by aligning shapes from the right. Stretches all 30 rows so p_g is subtracted from every particles position at once.

X: (30, 5) p_val: (30,) p_g: (5,) p_g-X: (30, 5) better: (30,) P[better]: (0, 5)
## 1.3 Classes (4 points)

(a) `f = Booth()` runs which `__init__` method(s), in what order? Which line sets `f.lower`?

It runs Booth.__init__ (pso/functions.py:65) first, which immediately calls super().__init__(2, -10.0, 10.0, [1.0, 3.0], 0.0) (pso/functions.py:66), which then runs Objective.__init__ (pso/functions.py:25).

The line that sets f.lower is self.lower = lower at pso/functions.py:27 (inside Objective.__init__).

(b) Which method runs for each of: `f(X)`, `len(swarm)`, `print(swarm)`?

f(X) runs Objective.__call__ (pso/functions.py:32) — inherited by Booth (which in turn calls self.value(X)).

len(swarm) runs Swarm.__len__ (pso/swarm.py:47).

print(swarm) runs Swarm.__repr__ (pso/swarm.py:51), because Swarm does not define __str__, so print() falls back to __repr__.

(c) `__repr__` is written once, in `Objective`. Why does `repr(Booth())` give `Booth(dim=2)`, not
`Objective(dim=2)`?

(c) Why repr(Booth()) gives Booth(dim=2):

In Objective.__repr__ (pso/functions.py:47), the return statement uses type(self).__name__ instead of hardcoding "Objective". When called on a Booth instance, type(self) is Booth, so type(self).__name__ evaluates to "Booth".

(d) `Booth` has no `__call__` method. Run `Booth()([1, 2, 3])`. What happens, and which line of code
makes it happen?

Even though Booth does not define __call__, it inherits Objective.__call__ (pso/functions.py:32).

Passing [1, 2, 3] gives X shape (1, 3), so X.shape[1] (3) does not match self.dim (2).

It raises a ValueError: Booth(dim=2) takes points with 2 coordinates, not 3.

The lines that make this happen are the check if X.shape[1] != self.dim: at pso/functions.py:35 and raise ValueError(...) at pso/functions.py:36-37.

## 1.4 Copies (3 points)

(a) In `Swarm.best`, delete `.copy()`. Then run:

```python
from pso import Swarm, Rastrigin
swarm = Swarm(Rastrigin(dim=2), seed=7)
x, value = swarm.run(10)
print(x, value)
swarm.run(40)
print(x, value)
```

What changes between the two prints, what does not, and why? Is the second print still true? Put
`.copy()` back.

        x silently changed from [0.95623059, -0.00644236] to [0.00475147, 0.00495285], while value stayed 1.2983885711893492.

Because Rastrigin(2)([0.00475147, 0.00495285]) is near 0 (not 1.298), the second print is no longer true.
(b) An AI tool may tell you that the `.copy()` in `self.P = self.X.copy()` (in `__init__`) is needed,
or else the personal bests would move with the particles. Delete that `.copy()`, then run `pytest`
and `run_demo.py`. Does anything change? Explain why. (Hint: does `step` change the array `self.X` in
place, or make a new array?) Put `.copy()` back.
        No. pytest still passes (4 passed) and run_demo.py produces the exact same numbers and plot (best=7.551e-06

        n Swarm.step (pso/swarm.py:69), the line self.X = np.clip(self.X + self.V, self.f.lower, self.f.upper) creates a new NumPy array and reassigns self.X to it. it does not modify the original array in place. Because self.P keeps pointing to the original starting array, self.P and self.X are already separate objects after the very first step  so the personal bests never shift with the particles.
## 1.5 Who calls whom (3 points)

Ask an AI tool for the call graph of one run of `run_demo.py`: which functions and methods call which
(including the dunder methods, and the methods of `Objective` and its subclasses). Paste its answer
here, exactly as it gave it. Then check every edge in the code. List the edges it got right, the ones
it missed, and the ones it made up, each with the line of code that shows it.

        Here is the call graph for one run of run_demo.py (covering the pso package functions, methods, and dunder methods):

run_demo.py

→ Rastrigin.__init__

→ Objective.__init__

→ Swarm.__init__

→ Objective.__call__ (via f(self.X))

→ Rastrigin.value

→ Swarm.best_value

→ Swarm.run

→ Swarm.step

→ Swarm.inertia

→ Objective.__call__ (via self.f(self.X))

→ Rastrigin.value

→ Swarm.best_value

→ Swarm.best

→ Swarm.best_value

→ Swarm.__repr__ (via print(swarm) and f"{swarm!r}")

→ Objective.__repr__ (via {self.f!r})

→ Swarm.__len__ (via len(self))

→ Swarm.best_value

→ plot_function

→ plot_swarm

→ Swarm.best

→ Swarm.best_value

                what it got right :
                run_demo.py:12 → Rastrigin.__init__ → Objective.__init__ (pso/functions.py:80)

run_demo.py:13 → Swarm.__init__ → Objective.__call__ (pso/swarm.py:42) → Rastrigin.value (pso/functions.py:38)

Swarm.__init__ → Swarm.best_value (pso/swarm.py:45)

run_demo.py:17 → Swarm.run → Swarm.step (pso/swarm.py:81)

Swarm.step → Swarm.inertia (pso/swarm.py:65), Objective.__call__ (pso/swarm.py:70), and Swarm.best_value (pso/swarm.py:76)

Swarm.run → Swarm.best (pso/swarm.py:82) → Swarm.best_value (pso/swarm.py:86)

run_demo.py:18, 24 → Swarm.__repr__ → Objective.__repr__ (pso/swarm.py:52), Swarm.__len__ (pso/swarm.py:52), and Swarm.best_value (pso/swarm.py:53)

run_demo.py:19 → plot_function and run_demo.py:20 → plot_swarm

run_demo.py:22 → Swarm.best → Swarm.best_value (pso/swarm.py:86)

        what it missed :
        plot_function → Objective.__call__ (which calls Rastrigin.value) at pso/plots.py:15

plot_swarm → Swarm.best (which calls Swarm.best_value) at pso/plots.py:25

did not make upany edges.
## 1.6 When the AI was wrong (2 points)

Describe one place in Part 1 where an AI answer was wrong, vague, or misleading, and how you found
out. If you never caught it out, say so, quote the answer you checked most carefully, and say how you
checked it.

        In Part 1.5, the AI's call graph for run_demo.py was incomplete: it listed run_demo.py -> plot_function and run_demo.py -> plot_swarm, but treated both plotting functions as dead ends because I had not pasted pso/plots.py into the prompt. I caught this by running run_demo.py with Python's sys.setprofile to trace every function call inside the project. The profiler output showed two edges the AI missed: plot_function calls Objective.__call__ (which calls Rastrigin.value) at pso/plots.py:15, and plot_swarm calls Swarm.best (which calls Swarm.best_value) at pso/plots.py:25
## Part 2: a test that fails

Pick one of your Part 2 tests. Break the code on purpose (for example, remove the `np.clip` of the
positions in `step`), run `pytest`, and paste the failure here. Then undo the change. Which test
caught it, and what did its message tell you?

Output:
(ece105) jaivenmcintosh@Jaivens-Air Project_Code % pytest
==================== test session starts ====================
platform darwin -- Python 3.14.7, pytest-9.1.1, pluggy-1.6.0
rootdir: /Users/jaivenmcintosh/PSO_MCINTOSH/Project_Code
configfile: pyproject.toml
testpaths: tests
collected 12 items                                          

tests/test_functions.py .....                         [ 41%]
tests/test_swarm.py ..F....                           [100%]

========================= FAILURES ==========================
______________________ test_in_bounds _______________________

    def test_in_bounds():
        f = Rastrigin(3)
        swarm = Swarm(f, seed=0)
        for _ in range(50):
            swarm.step()
>           assert np.all(swarm.X >= f.lower)
E           assert np.False_
E            +  where np.False_ = <function all at 0x106f0f8b0>(array([[ 2.1927934 , -0.30938405, -5.40400479],\n       [-2.90275701,  1.15988725,  2.17861711],\n       [-0.11612209,  ...4784348,  0.87844558],\n       [ 0.63641773,  1.43665567,  0.11410307],\n       [ 2.37629119, -1.89508984,  1.85265965]]) >= -5.12)
E            +    where <function all at 0x106f0f8b0> = np.all
E            +    and   array([[ 2.1927934 , -0.30938405, -5.40400479],\n       [-2.90275701,  1.15988725,  2.17861711],\n       [-0.11612209,  ...4784348,  0.87844558],\n       [ 0.63641773,  1.43665567,  0.11410307],\n       [ 2.37629119, -1.89508984,  1.85265965]]) = Swarm(Rastrigin(dim=3), n_particles=30, t=1, best=22.81).X
E            +    and   -5.12 = Rastrigin(dim=3).lower

tests/test_swarm.py:30: AssertionError
================== short test summary info ==================
FAILED tests/test_swarm.py::test_in_bounds - assert np.False_
=============== 1 failed, 11 passed in 0.52s ========


- Removing np.clip caused test_in_bounds to fail at tests/test_swarm.py:30 (assert np.all(swarm.X >= f.lower)) on step t=1, showing a particle moved to -5.404, outside Rastrigin's lower bound of -5.12