# Part 4: does a falling inertia weight help?

Your name:

## The results

Paste the table that `python compare.py` prints:

```
(paste here)
```

The convergence of both swarms on the four functions:

![Convergence of Swarm and LinearInertiaSwarm](compare.png)

## Discussion (200 to 300 words)

Your interpretation of your numbers, in your own words: an AI tool may criticize your draft, but it
may not write it. Answer these questions:

1. On which functions does `LinearInertiaSwarm` end closer to the minimum than `Swarm`? On which is
   it no better, or worse?
2. Do the mean, the median, and the success rate tell the same story? Where they disagree, find the
   runs that cause it (look at the final gaps, seed by seed), and say which number you trust and why.
3. In the plot, when does each swarm make most of its progress? Connect that to the inertia weight:
   0.729 at every step for `Swarm`, and 0.9 falling to 0.4 for `LinearInertiaSwarm`.
4. Is 20 runs enough to be sure? What experiment would make you more confident?

A mixed or negative result, reported honestly and explained, earns full credit.


# Part 4: does a falling inertia weight help?

Your name: Jaiven McIntosh

## The results

```text
function           swarm                      mean     median        std  success
--------------------------------------------------------------------------------
Sphere(dim=10)     Swarm                 6.072e-10  2.822e-10  9.109e-10    100%
Sphere(dim=10)     LinearInertiaSwarm    3.539e-14  5.386e-15  5.201e-14    100%
Rosenbrock(dim=10) Swarm                 2.377e+01  5.653e+00  6.606e+01      0%
Rosenbrock(dim=10) LinearInertiaSwarm    8.329e+00  5.935e+00  1.217e+01      0%
Rastrigin(dim=10)  Swarm                 7.242e+00  6.965e+00  3.208e+00      0%
Rastrigin(dim=10)  LinearInertiaSwarm    8.115e+00  6.965e+00  3.337e+00      0%
Ackley(dim=10)     Swarm                 2.250e-04  1.696e-04  1.527e-04     15%
Ackley(dim=10)     LinearInertiaSwarm    8.232e-02  1.709e-06  3.588e-01     95%
```

The convergence of both swarms on the four functions:

![Convergence of Swarm and LinearInertiaSwarm](compare.png)

## Discussion

The results show that LinearInertiaSwarm performed better than regular Swarm on some functions, but not all. On Sphere, both algorithms reached a 100% success rate, but LinearInertiaSwarm achieved a much lower mean (3.539e-14 vs. 6.072e-10) and median (5.386e-15 vs. 2.822e-10). On Ackley, LinearInertiaSwarm also performed much better in typical runs, reaching a 95% success rate compared to Swarm's 15%. On Rastrigin, regular Swarm had a slightly lower mean (7.242 vs. 8.115) while both shared the same median (6.965). On Rosenbrock, neither algorithm succeeded, and while LinearInertiaSwarm had a lower mean (8.329 vs. 23.77), Swarm actually had a slightly lower median (5.653 vs. 5.935).

The mean, median, and success rate strongly disagreed where outlier runs skewed the average. On Ackley, LinearInertiaSwarm had a low median of 1.709e-06 and 95% success, yet its mean spiked to 8.232e-02 because of a single failed run, seed 8, which ended with a gap of 1.6462. Similarly, on Rosenbrock, seeds 8 (304.5105) and 12 (72.2305) inflated Swarm's mean, while seed 6 (60.6467) inflated LinearInertiaSwarm's mean. Because single outliers distort the average, I trust the median and success rate more for typical performance.

In compare.png, Swarm (constant w = 0.729) improved faster during early iterations, whereas LinearInertiaSwarm (w falling from 0.9 to 0.4) started slower while exploring broadly at high inertia. Around steps 130–140 on Sphere and Ackley, once w dropped low enough to favor local refinement, LinearInertiaSwarm passed Swarm.

Finally, 20 runs are not enough to be fully confident because one outlier heavily shifts the mean. Running 50–100 seeds, increasing n_iter, and testing different dimensions and inertia schedules would give more reliable conclusions.