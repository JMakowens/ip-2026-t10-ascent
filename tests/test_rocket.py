import pytest

from ascent.rocket import thrust


def test_thrust_equals_mass_flow_rate_times_exhaust_velocity():
    assert thrust(10.0, 3000.0) == pytest.approx(30000.0)


def test_thrust_rejects_zero_mass_flow_rate():
    with pytest.raises(ValueError):
        thrust(0.0, 3000.0)


def test_thrust_rejects_negative_mass_flow_rate():
    with pytest.raises(ValueError):
        thrust(-1.0, 3000.0)


def test_thrust_rejects_zero_exhaust_velocity():
    with pytest.raises(ValueError):
        thrust(10.0, 0.0)


def test_thrust_rejects_negative_exhaust_velocity():
    with pytest.raises(ValueError):
        thrust(10.0, -3000.0)
