import pytest

from power import min_detectable_effect, power_for_n, sample_size_two_proportions


def test_sample_size_grows_as_the_effect_shrinks():
    wide = sample_size_two_proportions(0.10, 0.15)
    narrow = sample_size_two_proportions(0.10, 0.11)
    assert narrow > wide > 0


def test_sample_size_is_an_inverse_of_power():
    n = sample_size_two_proportions(0.10, 0.12, alpha=0.05, power=0.8)
    assert power_for_n(0.10, 0.12, n, alpha=0.05) >= 0.8
    assert power_for_n(0.10, 0.12, n - 1, alpha=0.05) < 0.8


def test_known_order_of_magnitude_for_a_20_percent_lift():
    # baseline 10 percent, absolute lift 2 points, 80 percent power at 5 percent alpha
    n = sample_size_two_proportions(0.10, 0.12)
    assert 3500 < n < 4500


def test_power_increases_with_n_and_with_effect_size():
    assert power_for_n(0.10, 0.12, 500) < power_for_n(0.10, 0.12, 5000)
    assert power_for_n(0.10, 0.11, 5000) < power_for_n(0.10, 0.15, 5000)


def test_power_equals_alpha_when_there_is_no_effect():
    assert power_for_n(0.10, 0.10, 1000) == pytest.approx(0.05)


def test_min_detectable_effect_round_trips_through_power():
    n = 2000
    mde = min_detectable_effect(0.10, n, alpha=0.05, power=0.8)
    assert mde > 0.10
    assert power_for_n(0.10, mde, n, alpha=0.05) == pytest.approx(0.8, abs=1e-6)


def test_validation():
    with pytest.raises(ValueError):
        sample_size_two_proportions(0.1, 0.1)
    with pytest.raises(ValueError):
        sample_size_two_proportions(0.0, 0.1)
    with pytest.raises(ValueError):
        sample_size_two_proportions(0.1, 0.2, power=1.0)
    with pytest.raises(ValueError):
        power_for_n(0.1, 0.2, 0)
    with pytest.raises(ValueError):
        min_detectable_effect(0.5, 2, power=0.99)     # n=2 cannot reach 99 percent power
