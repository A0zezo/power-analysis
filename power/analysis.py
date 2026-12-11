"""Sample size and power for a two-arm test of proportions.

Normal approximation throughout, the same one every A/B calculator uses:
  n per arm = (z_{1-a/2} * sqrt(2*p_bar*(1-p_bar)) + z_{power} * sqrt(p1(1-p1)+p2(1-p2)))^2 / (p2-p1)^2
where p_bar is the pooled rate. The demo checks the formula against simulated
experiments instead of trusting it.
"""
from __future__ import annotations

from statistics import NormalDist

_NORMAL = NormalDist()


def _z(p: float) -> float:
    if not 0.0 < p < 1.0:
        raise ValueError("probability must be strictly between 0 and 1")
    return _NORMAL.inv_cdf(p)


def sample_size_two_proportions(p1: float, p2: float, alpha: float = 0.05,
                                power: float = 0.8) -> int:
    """Number of subjects needed in each arm. Rounds up."""
    for name, value in (("p1", p1), ("p2", p2)):
        if not 0.0 < value < 1.0:
            raise ValueError(f"{name} must be strictly between 0 and 1")
    if p1 == p2:
        raise ValueError("p1 and p2 must differ")
    if not 0.0 < alpha < 1.0 or not 0.0 < power < 1.0:
        raise ValueError("alpha and power must be strictly between 0 and 1")
    p_bar = (p1 + p2) / 2.0
    z_alpha = _z(1 - alpha / 2)
    z_power = _z(power)
    numerator = (z_alpha * (2 * p_bar * (1 - p_bar)) ** 0.5
                 + z_power * (p1 * (1 - p1) + p2 * (1 - p2)) ** 0.5) ** 2
    return int(-(-numerator // (p2 - p1) ** 2))          # ceiling


def power_for_n(p1: float, p2: float, n: int, alpha: float = 0.05) -> float:
    """Probability of a significant result with n subjects per arm."""
    if n < 1:
        raise ValueError("n must be at least 1")
    if p1 == p2:
        return float(alpha)
    p_bar = (p1 + p2) / 2.0
    z_alpha = _z(1 - alpha / 2)
    se_null = (2 * p_bar * (1 - p_bar) / n) ** 0.5
    se_alt = ((p1 * (1 - p1) + p2 * (1 - p2)) / n) ** 0.5
    if se_alt == 0:
        return 1.0
    return float(1.0 - _NORMAL.cdf((z_alpha * se_null - abs(p2 - p1)) / se_alt))


two_proportion_test_power = power_for_n


def min_detectable_effect(p1: float, n: int, alpha: float = 0.05, power: float = 0.8,
                          upper: float = 0.999) -> float:
    """Smallest p2 above p1 that n per arm can detect at the requested power."""
    if not 0.0 < p1 < 1.0:
        raise ValueError("p1 must be strictly between 0 and 1")
    if power_for_n(p1, upper, n, alpha) < power:
        raise ValueError("no effect below 1.0 reaches that power at this sample size")
    lo, hi = p1, upper
    for _ in range(200):
        mid = (lo + hi) / 2
        if power_for_n(p1, mid, n, alpha) >= power:
            hi = mid
        else:
            lo = mid
    return hi
