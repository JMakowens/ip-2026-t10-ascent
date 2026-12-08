from ascent.cli import main


def test_cli_fly_prints_summary(tmp_path, capsys) -> None:
    rocket_file = tmp_path / "rocket.json"
    rocket_file.write_text("{}", encoding="utf-8")

    exit_code = main(["fly", str(rocket_file)])
    assert exit_code == 0
    out = capsys.readouterr().out
    assert "mass flow 2.781 kg/s, burn time 71.9 s" in out
    assert "burnout: altitude 44.6 km, velocity 1665.0 m/s" in out
    assert "apogee: 185.9 km at 241.7 s" in out
    assert "acceleration: 1.04 g at lift-off, 5.12 g at burnout" in out


def test_cli_plot_saves_image(tmp_path, capsys) -> None:
    rocket_file = tmp_path / "rocket.json"
    rocket_file.write_text("{}", encoding="utf-8")
    out_png = tmp_path / "out" / "ascent.png"

    exit_code = main(["plot", str(rocket_file), "--out", str(out_png)])
    assert exit_code == 0
    assert out_png.is_file()
    assert "Saved plot to" in capsys.readouterr().out


def test_cli_missing_file_returns_error(capsys) -> None:
    exit_code = main(["fly", "nonexistent.json"])
    assert exit_code == 1
    assert "Error:" in capsys.readouterr().err
