# AI log: ECE 105 project

Your name: Jaiven McIntosh

Tools you used (for example ChatGPT Edu, GitHub Copilot): Gemini google

Add an entry each time you use an AI tool for the project, in any part. Paste the prompt and the
answer (or a link to the shared conversation), then say what you did with it. Short is fine; honest
is required. Using AI without logging it is an academic integrity violation (syllabus).

## Entry 1

- Date and part: 11/28, Setup & Part 1.1–1.4
- Tool: Gemini
- My prompt:

  Asked for step-by-step guidance on setting up the repository, verifying `pytest` and `run_demo.py`, working through Part 1.1–1.4 (including why removing `.copy()` in `self.P = self.X.copy()` does not change anything), and fixing a `SyntaxError` in `pso/swarm.py` plus untracked starter files in Git.

- Its answer:

  Explained that `Swarm.step` reassigns `self.X` to a new array via `np.clip(...)` rather than modifying it in place, pointed out the accidental extra comma before `.copy()` on line 86 of `pso/swarm.py`, and gave the Git commands to commit the starter code to `main` and sync the `answers` branch.

- What I accepted, changed, or rejected, and why; how I checked it:

  Accepted the explanation and fixes. I tested removing `.copy()` in `pso/swarm.py`, ran `pytest` (4 passed) and `python run_demo.py` (same `best=7.551e-06` output), restored `.copy()`, and verified with `git status` and `git branch -a`.

## Entry 2

- Date and part: 11/29, Part 1.5 & 1.6
- Tool: Gemini
- My prompt:

  Pasted `run_demo.py` and asked for the call graph of one run of `run_demo.py` for Part 1.5, a command to verify the call edges, and a draft for Part 1.6.

- Its answer:

  Generated a bulleted call graph starting from `run_demo.py` through `Rastrigin`, `Objective`, `Swarm`, `plot_function`, and `plot_swarm`, and provided a one-line Python `sys.setprofile` command to trace all calls inside the project folder.

- What I accepted, changed, or rejected, and why; how I checked it:

  Pasted the AI's call graph verbatim into `answers.md` as required, then ran the `sys.setprofile` command to check every edge. I caught two edges the AI missed because it had not seen `pso/plots.py`: `plot_function -> Objective.__call__` (`pso/plots.py:15`) and `plot_swarm -> Swarm.best` (`pso/plots.py:25`), and documented this in Part 1.5 and 1.6.

## Entry 3

- Date and part: 11/29, Part 2
- Tool: Gemini
- My prompt:

  Pasted `tests/test_functions.py` and `tests/test_swarm.py` and asked for the required Part 2 unit tests plus two custom tests, and how to test an intentional failure.

- Its answer:

  Provided `test_known_minimum`, `test_one_value_per_row`, and `test_repr_and_wrong_dim` for `tests/test_functions.py`, and `test_in_bounds`, `test_history_never_increases`, `test_same_seed_same_result`, `test_finds_sphere_minimum`, and `test_personal_best_and_copy` for `tests/test_swarm.py`. Suggested temporarily removing `np.clip` in `pso/swarm.py` to confirm `test_in_bounds` catches it.

- What I accepted, changed, or rejected, and why; how I checked it:

  Added all 8 tests and ran `pytest` (12 passed in 0.37s). Temporarily removed `np.clip` in `pso/swarm.py` and verified `test_in_bounds` failed at `tests/test_swarm.py:30` with a coordinate of `-5.404` below `-5.12`, recorded the output in `answers.md`, restored `pso/swarm.py`, and re-ran `pytest` (12 passed in 0.36s).

## Entry 4

- Date and part: 12/7, Part 3a
- Tool: Gemini
- My prompt:

  1. Pasted `pso/functions.py` with the `Ackley` and `Rosenbrock` starter stubs to implement Part 3a and add tests.
  2. Pasted the `pytest` `ImportError: cannot import name 'Ackley' from 'pso'` error.
  3. Pasted the `pytest` `SyntaxError: invalid syntax` error on line 14 of `pso/__init__.py`.

- Its answer:

  Implemented `Ackley` and `Rosenbrock` in `pso/functions.py`:
  ```python
  class Ackley(Objective):
      def __init__(self, dim=2):
          super().__init__(dim, -32.768, 32.768, np.zeros(dim), 0.0)

      def value(self, X):
          m2 = np.mean(X**2, axis=1)
          mc = np.mean(np.cos(2 * np.pi * X), axis=1)
          return -20 * np.exp(-0.2 * np.sqrt(m2)) - np.exp(mc) + 20 + np.e

  class Rosenbrock(Objective):
      def __init__(self, dim=2):
          super().__init__(dim, -5.0, 10.0, np.ones(dim), 0.0)

      def value(self, X):
          return np.sum(100 * (X[:, 1:] - X[:, :-1]**2)**2 + (1 - X[:, :-1])**2, axis=1)
  ```
  Added `Ackley(3)` and `Rosenbrock(3)` to `test_known_minimum` and `test_one_value_per_row`, and added `test_ackley_by_hand` and `test_rosenbrock_by_hand` in `tests/test_functions.py`.
  Exported both classes in `pso/__init__.py` and pointed out the missing commas on line 14:
  ```python
  from pso.functions import Objective, Sphere, Booth, Rastrigin, Ackley, Rosenbrock
  ```

- What I accepted, changed, or rejected, and why; how I checked it:

  Accepted the vectorized `Ackley` and `Rosenbrock` implementations, the unit tests, and the `pso/__init__.py` import line. Fixed my missing commas on line 14 of `pso/__init__.py` and ran `pytest` in the `ece105` environment to confirm all 14 tests pass, including the hand-checked docstring values (`Ackley` at `(0, 0)` and `(1, 1)`, and `Rosenbrock` at `(0, 0)`, `(-1, 1)`, `(2, 2)`, and `(1, 1)`).


## Entry 5

- Date and part: 12/7, Part 3b
- Tool: Gemini
- My prompt:

  1. Pasted `pso/variants.py` with the `LinearInertiaSwarm` starter stub to implement Part 3b and add tests.
  2. Pasted the `pytest` `NameError: name 'Swarm' is not defined` and `IndentationError: unexpected indent` errors in `pso/variants.py`.

- Its answer:

  Implemented `LinearInertiaSwarm.__init__` and `LinearInertiaSwarm.inertia` in `pso/variants.py`, exported `LinearInertiaSwarm` in `pso/__init__.py`, and added `test_linear_inertia_schedule` and `test_linear_inertia_finds_sphere_minimum` to `tests/test_swarm.py`. Pointed out the missing `from pso.swarm import Swarm` import and extra indentation in `pso/variants.py`.

- What I accepted, changed, or rejected, and why; how I checked it:

  Accepted the implementation and tests, restored the `Swarm` import and fixed the indentation in `pso/variants.py`, updated `pso/__init__.py` and `tests/test_swarm.py`, and ran `pytest` to confirm all 16 tests pass (including checking `w = 0.9` at `t = 0`, `0.65` at `t = 100`, and `0.4` at `t = 200` and `t = 250`).

## Entry 6

- Date and part: 12/7, Part 4
- Tool: Gemini
- My prompt:

  1. Pasted `pso/experiment.py`, `compare.py`, and `pso/plots.py` to implement `run_trials`, `summarize`, `tests/test_experiment.py`, and `compare.py`.
  2. Pasted the circular `ImportError` after accidentally pasting `compare.py` into `pso/plots.py`.
  3. Pasted my `results.md` draft and seed-by-seed outlier output and asked for feedback/edits.

- Its answer:

  Implemented `run_trials` and `summarize` in `pso/experiment.py`, exported them in `pso/__init__.py`, provided unit tests in `tests/test_experiment.py`, and completed `compare.py`. Showed how to restore `pso/plots.py` with `git restore`, provided a one-liner to inspect seed-by-seed gaps on `Ackley` and `Rosenbrock`, and critiqued my `results.md` draft

- What I accepted, changed, or rejected, and why; how I checked it:

  Accepted the code implementations and tests, restored `pso/plots.py`, and ran `pytest` (19 passed in 3.47s) and `python compare.py` to generate `compare.png` and the summary table. Ran the seed-by-seed check to confirm the exact outliers (seed 8 on `Ackley` for `LinearInertiaSwarm`, and seeds 8, 12, and 6 on `Rosenbrock`), and revised my `results.md` Discussion in my own words.