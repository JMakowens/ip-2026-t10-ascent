import json
import pytest
from ascent.io import load_rocket


def test_load_example_rocket() -> None:
    cfg = load_rocket("data/rocket.json")
    assert cfg.dry_mass_kg == 100.0
    assert cfg.propellant_mass_kg == 200.0
    assert cfg.thrust_n == 6000.0
    assert cfg.isp_s == 220.0
    assert cfg.step_s == 0.1


def test_load_missing_file() -> None:
    with pytest.raises(ValueError, match="file not found"):
        load_rocket("data/does_not_exist.json")


def test_load_malformed_json(tmp_path) -> None:
    bad_file = tmp_path / "broken.json"
    bad_file.write_text("{not valid json", encoding="utf-8")
    with pytest.raises(ValueError, match="invalid JSON"):
        load_rocket(bad_file)


def test_load_non_object_json(tmp_path) -> None:
    bad_file = tmp_path / "list.json"
    bad_file.write_text("[1, 2, 3]", encoding="utf-8")
    with pytest.raises(ValueError, match="expected a JSON object"):
        load_rocket(bad_file)


def test_load_missing_field(tmp_path) -> None:
    bad_file = tmp_path / "missing.json"
    bad_file.write_text(json.dumps({"dry_mass_kg": 100}), encoding="utf-8")
    with pytest.raises(ValueError, match="missing required field"):
        load_rocket(bad_file)


def test_load_non_numeric_field(tmp_path) -> None:
    bad_file = tmp_path / "string.json"
    bad_file.write_text(
        json.dumps({"dry_mass_kg": "100", "propellant_mass_kg": 200, "thrust_n": 6000, "isp_s": 220, "step_s": 0.1}),
        encoding="utf-8",
    )
    with pytest.raises(ValueError, match="must be a number"):
        load_rocket(bad_file)


def test_load_invalid_field(tmp_path) -> None:
    bad_file = tmp_path / "bad.json"
    bad_file.write_text(
        json.dumps({"dry_mass_kg": -5, "propellant_mass_kg": 200, "thrust_n": 6000, "isp_s": 220, "step_s": 0.1}),
        encoding="utf-8",
    )
    with pytest.raises(ValueError, match="dry_mass_kg"):
        load_rocket(bad_file)
