
import pytest
from ascent.io import RocketConfig
from ascent.physics import simulate_ascent


def test_example_rocket_simulation() -> None:
    cfg = RocketConfig(
        dry_mass_kg=100.0,
        propellant_mass_kg=200.0,
        thrust_n=6000.0,
        isp_s=220.0,
        step_s=0.1,
    )
    res = simulate_ascent(cfg)
    ana = res.analytical

    assert ana.mass_flow_kg_s == pytest.approx(2.781, rel=5e-3)
    assert ana.burn_time_s == pytest.approx(71.9, rel=5e-3)
    assert res.burnout_altitude_m / 1000.0 == pytest.approx(44.6, rel=5e-3)
    assert res.burnout_velocity_m_s == pytest.approx(1665.0, rel=5e-3)
    assert res.apogee_altitude_m / 1000.0 == pytest.approx(185.9, rel=5e-3)
    assert res.apogee_time_s == pytest.approx(241.7, rel=5e-3)
    assert ana.liftoff_accel_g == pytest.approx(1.04, rel=5e-3)
    assert ana.burnout_accel_g == pytest.approx(5.12, rel=5e-3)

