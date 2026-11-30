import pytest

from ascent.rocket import burn_time, thrust


def test_burn_time_divides_propellant_mass_by_mass_flow_rate():
    assert burn_time(100.0, 10.0) == pytest.approx(10.0)


def test_burn_time_rejects_zero_propellant_mass():
    with pytest.raises(ValueError):
        burn_time(0.0, 10.0)


def test_burn_time_rejects_negative_propellant_mass():
    with pytest.raises(ValueError):
        burn_time(-1.0, 10.0)


def test_burn_time_rejects_zero_mass_flow_rate():
    with pytest.raises(ValueError):
        burn_time(100.0, 0.0)


def test_burn_time_rejects_negative_mass_flow_rate():
    with pytest.raises(ValueError):
        burn_time(100.0, -10.0)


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
