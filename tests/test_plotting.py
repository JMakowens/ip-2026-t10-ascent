from types import SimpleNamespace

from ascent.plotting import plot_ascent


def test_plot_ascent_creates_png(tmp_path) -> None:
    dummy_result = SimpleNamespace(
        time_s=[0.0, 1.0, 2.0],
        sim_altitude_m=[0.0, 100.0, 400.0],
        sim_velocity_m_s=[0.0, 100.0, 200.0],
        sim_accel_g=[1.0, 1.5, 2.0],
    )
    out_file = tmp_path / "ascent.png"
    saved = plot_ascent(dummy_result, out_path=out_file)

    assert saved == out_file
    assert out_file.is_file()
    assert out_file.stat().st_size > 0
