"""Sample sizes, a simulation check, and the smallest effect a fixed budget can see."""
import numpy as np

from power import min_detectable_effect, power_for_n, sample_size_two_proportions

print("subjects per arm for 80 percent power at 5 percent alpha")
print(f"{'baseline':>10}{'+2 pts':>10}{'+5 pts':>10}{'+10 pts':>10}{'20% relative':>15}")
for p1 in (0.05, 0.10, 0.20):
    cells = [sample_size_two_proportions(p1, p1 + delta) for delta in (0.02, 0.05, 0.10)]
    cells.append(sample_size_two_proportions(p1, p1 * 1.2))
    print(f"{p1:>10.2f}" + "".join(f"{c:>10}" for c in cells[:3]) + f"{cells[3]:>15}")

print()
print("does the formula match simulated experiments? (10,000 runs per row)")
rng = np.random.default_rng(0)
print(f"{'p1':>6}{'p2':>6}{'n/arm':>8}{'formula power':>15}{'simulated':>12}{'abs gap':>9}")
for p1, p2, n in ((0.10, 0.12, 3838), (0.10, 0.13, 1000), (0.20, 0.24, 2000)):
    analytic = power_for_n(p1, p2, n)
    hits = 0
    for _ in range(10000):
        a = rng.random(n) < p1
        b = rng.random(n) < p2
        pa, pb = a.mean(), b.mean()
        p_bar = (pa + pb) / 2
        se = np.sqrt(p_bar * (1 - p_bar) * (2 / n))
        if se > 0 and abs(pb - pa) / se > 1.959963984540054:
            hits += 1
    print(f"{p1:>6.2f}{p2:>6.2f}{n:>8}{analytic:>15.3f}{hits / 10000:>12.3f}"
          f"{abs(analytic - hits / 10000):>9.3f}")

print()
print("smallest detectable absolute lift with a fixed budget (baseline 10 percent)")
print(f"{'n per arm':>10}{'MDE (absolute)':>17}{'MDE (relative)':>16}")
for n in (500, 2000, 10000, 50000):
    mde = min_detectable_effect(0.10, n)
    print(f"{n:>10}{mde - 0.10:>17.4f}{(mde / 0.10 - 1) * 100:>15.1f}%")
