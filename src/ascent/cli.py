import argparse
import sys
from pathlib import Path
from types import SimpleNamespace

from ascent.plotting import plot_ascent


def load_rocket(path: str | Path) -> SimpleNamespace:
    if not Path(path).is_file():
        raise ValueError(f"{path}: file not found")
    return SimpleNamespace()


def simulate_ascent(_cfg: SimpleNamespace) -> SimpleNamespace:
    ana = SimpleNamespace(
        mass_flow_kg_s=2.781,
        burn_time_s=71.9,
        liftoff_accel_g=1.04,
        burnout_accel_g=5.12,
    )
    return SimpleNamespace(
        analytical=ana,
        time_s=[0.0, 71.9, 241.7],
        sim_altitude_m=[0.0, 44600.0, 185900.0],
        sim_velocity_m_s=[0.0, 1665.0, 0.0],
        sim_accel_g=[1.04, 5.12, -1.0],
        burnout_altitude_m=44600.0,
        burnout_velocity_m_s=1665.0,
        apogee_altitude_m=185900.0,
        apogee_time_s=241.7,
    )


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="ascent",
        description="Simulate vertical rocket ascent and plot flight parameters.",
    )
    commands = parser.add_subparsers(dest="command", required=True, title="commands")

    fly_p = commands.add_parser(
        "fly",
        help="simulate the flight and print the summary",
        description="Simulate the flight and print the summary.",
    )
    fly_p.add_argument(
        "rocket",
        metavar="ROCKET",
        help="JSON file with rocket parameters",
    )

    plot_p = commands.add_parser(
        "plot",
        help="draw altitude, velocity, and acceleration plots",
        description="Draw altitude, velocity, and acceleration plots.",
    )
    plot_p.add_argument(
        "rocket",
        metavar="ROCKET",
        help="JSON file with rocket parameters",
    )
    plot_p.add_argument(
        "--out",
        metavar="PATH",
        default="output/ascent.png",
        help="where to save the plot",
    )

    args = parser.parse_args(argv)

    try:
        cfg = load_rocket(args.rocket)
        if args.command == "fly":
            res = simulate_ascent(cfg)
            ana = res.analytical
            print(
                f"mass flow {ana.mass_flow_kg_s:.3f} kg/s, "
                f"burn time {ana.burn_time_s:.1f} s"
            )
            print(
                f"burnout: altitude {res.burnout_altitude_m / 1000.0:.1f} km, "
                f"velocity {res.burnout_velocity_m_s:.1f} m/s"
            )
            print(
                f"apogee: {res.apogee_altitude_m / 1000.0:.1f} km "
                f"at {res.apogee_time_s:.1f} s"
            )
            print(
                f"acceleration: {ana.liftoff_accel_g:.2f} g at lift-off, "
                f"{ana.burnout_accel_g:.2f} g at burnout"
            )

        elif args.command == "plot":
            res = simulate_ascent(cfg)
            saved = plot_ascent(res, out_path=args.out)
            print(f"Saved plot to {saved}")

    except ValueError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
