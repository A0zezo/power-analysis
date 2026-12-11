# power-analysis

Sample size, power and minimum detectable effect for a two-arm test of proportions, using the
normal approximation every A/B calculator uses, with the formula checked against simulated
experiments rather than trusted.

## Layout

```
power/analysis.py      sample_size_two_proportions, power_for_n, min_detectable_effect
tests/test_analysis.py 7 tests: inverse consistency, monotonicity, known magnitude, validation
demo.py               the runs whose output is below
```

## Run it

```
pip install -r requirements.txt
python demo.py
python -m pytest -q
```

## Real output

`python demo.py`:

```
subjects per arm for 80 percent power at 5 percent alpha
  baseline    +2 pts    +5 pts   +10 pts   20% relative
      0.05      2213       435       141           8158
      0.10      3841       686       199           3841
      0.20      6510      1094       294           1683

does the formula match simulated experiments? (10,000 runs per row)
    p1    p2   n/arm  formula power   simulated  abs gap
  0.10  0.12    3838          0.800       0.791    0.009
  0.10  0.13    1000          0.557       0.554    0.003
  0.20  0.24    2000          0.863       0.866    0.002

smallest detectable absolute lift with a fixed budget (baseline 10 percent)
 n per arm   MDE (absolute)  MDE (relative)
       500           0.0595           59.5%
      2000           0.0282           28.2%
     10000           0.0122           12.2%
     50000           0.0054            5.4%
```

`python -m pytest -q`:

```
7 passed in 0.01s
```

## What the numbers say

- At 80 percent power and 5 percent alpha, detecting a 2-point lift on a 10 percent baseline needs
  3841 subjects per arm; a 5-point lift needs 686 and a 10-point lift needs 199. A 20 percent
  relative lift on the same baseline is the same 2 points, so also 3841.
- The formula matches simulation: 0.800 predicted against 0.791 observed for 3838 per arm, 0.557
  against 0.554, 0.863 against 0.866, each over 10000 simulated experiments.
- With a fixed budget the smallest detectable absolute lift on a 10 percent baseline is 5.95 points
  at 500 per arm, 2.82 at 2000, 1.22 at 10000 and 0.54 at 50000. Sample size grows with the inverse
  square of the effect, which is the number that kills most experiment plans.

## Limits

- Two independent proportions, two-sided test, normal approximation, no continuity correction, no
  unequal allocation (the split is 50/50), no sequential testing or peeking.
- Continuous metrics (revenue per user, latency) are not covered: they need a variance estimate
  rather than a rate.
- The simulation uses the pooled-variance z-test, so it validates the formula under the same
  assumptions the formula makes. It is a check on the arithmetic, not on the assumptions.
- No correction for multiple comparisons or for guardrail metrics.
