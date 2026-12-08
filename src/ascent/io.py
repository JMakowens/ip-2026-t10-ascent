from dataclasses import dataclass
import json
from pathlib import Path


@dataclass(frozen=True)
class RocketConfig:
    dry_mass_kg: float
    propellant_mass_kg: float
    thrust_n: float
    isp_s: float
    step_s: float


REQUIRED_FIELDS = (
    "dry_mass_kg",
    "propellant_mass_kg",
    "thrust_n",
    "isp_s",
    "step_s",
)


def load_rocket(path: str | Path) -> RocketConfig:
    file_path = Path(path)
    if not file_path.is_file():
        raise ValueError(f"{file_path}: file not found")

    try:
        raw = json.loads(file_path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise ValueError(f"{file_path} (line {exc.lineno}): invalid JSON ({exc.msg})") from exc

    if not isinstance(raw, dict):
        raise ValueError(f"{file_path}: expected a JSON object")

    parsed: dict[str, float] = {}
    for field in REQUIRED_FIELDS:
        if field not in raw:
            raise ValueError(f"{file_path}: missing required field '{field}'")
        val = raw[field]
        if isinstance(val, bool) or not isinstance(val, (int, float)):
            raise ValueError(f"{file_path} (field '{field}'): must be a number, got {val!r}")
        if val <= 0:
            raise ValueError(f"{file_path} (field '{field}'): must be positive, got {val}")
        parsed[field] = float(val)

    return RocketConfig(**parsed)
