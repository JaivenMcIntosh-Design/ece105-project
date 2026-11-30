# AI log: ECE 105 project

Your name: Jaiven McIntosh

Tools you used (for example ChatGPT Edu, GitHub Copilot): Gemini

Add an entry each time you use an AI tool for the project, in any part. Paste the prompt and the
answer (or a link to the shared conversation), then say what you did with it. Short is fine; honest
is required. Using AI without logging it is an academic integrity violation (syllabus).

## Entry 1

- Date, and the part it was for (for example: 11/14, Part 1.2): 11/29, Setup & Part 1.1–1.4
- Tool: Gemini
- My prompt:

  Asked for step-by-step guidance on setting up the repository, verifying `pytest` and `run_demo.py`, working through Part 1.1–1.4 (including why removing `.copy()` in `self.P = self.X.copy()` does not change anything), and fixing a `SyntaxError` in `pso/swarm.py` plus untracked starter files in Git.

- Its answer (or a link):

  Explained that `Swarm.step` reassigns `self.X` to a new array via `np.clip(...)` rather than modifying it in place, pointed out the accidental extra comma before `.copy()` on line 86 of `pso/swarm.py`, and gave the Git commands to commit the starter code to `main` and sync the `answers` branch.

- What I accepted, changed, or rejected, and why; how I checked it:

  Accepted the explanation and fixes. I tested removing `.copy()` in `pso/swarm.py`, ran `pytest` (4 passed) and `python run_demo.py` (same `best=7.551e-06` output), restored `.copy()`, and verified with `git status` and `git branch -a`.

## Entry 2

- Date, and the part it was for (for example: 11/14, Part 1.2): 11/29, Part 1.5 & 1.6
- Tool: Gemini
- My prompt:

  Pasted `run_demo.py` and asked for the call graph of one run of `run_demo.py` for Part 1.5, a command to verify the call edges, and a draft for Part 1.6.

- Its answer (or a link):

  Generated a bulleted call graph starting from `run_demo.py` through `Rastrigin`, `Objective`, `Swarm`, `plot_function`, and `plot_swarm`, and provided a one-line Python `sys.setprofile` command to trace all calls inside the project folder.

- What I accepted, changed, or rejected, and why; how I checked it:

  Pasted the AI's call graph verbatim into `answers.md` as required, then ran the `sys.setprofile` command to check every edge. I caught two edges the AI missed because it had not seen `pso/plots.py`: `plot_function -> Objective.__call__` (`pso/plots.py:15`) and `plot_swarm -> Swarm.best` (`pso/plots.py:25`), and documented this in Part 1.5 and 1.6.

## Entry 3

- Date, and the part it was for (for example: 11/14, Part 1.2): 11/29, Part 2
- Tool: Gemini
- My prompt:

  Pasted `tests/test_functions.py` and `tests/test_swarm.py` and asked for the required Part 2 unit tests plus two custom tests, and how to test an intentional failure.

- Its answer (or a link):

  Provided `test_known_minimum`, `test_one_value_per_row`, and `test_repr_and_wrong_dim` for `tests/test_functions.py`, and `test_in_bounds`, `test_history_never_increases`, `test_same_seed_same_result`, `test_finds_sphere_minimum`, and `test_personal_best_and_copy` for `tests/test_swarm.py`. Suggested temporarily removing `np.clip` in `pso/swarm.py` to confirm `test_in_bounds` catches it.

- What I accepted, changed, or rejected, and why; how I checked it:

  Added all 8 tests and ran `pytest` (12 passed in 0.37s). Temporarily removed `np.clip` in `pso/swarm.py` and verified `test_in_bounds` failed at `tests/test_swarm.py:30` with a coordinate of `-5.404` below `-5.12`, recorded the output in `answers.md`, restored `pso/swarm.py`, and re-ran `pytest` (12 passed in 0.36s).