from pathlib import Path
from typing import Any

import matplotlib.pyplot as plt


def plot_ascent(result: Any, out_path: str | Path = "output/ascent.png") -> Path:
    output = Path(out_path)
    output.parent.mkdir(parents=True, exist_ok=True)

    t = result.time_s

    fig, axes = plt.subplots(3, 1, figsize=(9, 10), sharex=True)

    # 1. Altitude [km]
    axes[0].plot(t, [h / 1000.0 for h in result.sim_altitude_m], linewidth=2)
    axes[0].set_ylabel("Altitude [km]")
    axes[0].set_title("Rocket Vertical Ascent")
    axes[0].grid(True, alpha=0.3)

    # 2. Velocity [m/s]
    axes[1].plot(t, result.sim_velocity_m_s, linewidth=2)
    axes[1].set_ylabel("Velocity [m/s]")
    axes[1].grid(True, alpha=0.3)

    # 3. Acceleration [g]
    axes[2].plot(t, result.sim_accel_g, linewidth=2)
    axes[2].set_ylabel("Acceleration [g]")
    axes[2].set_xlabel("Time [s]")
    axes[2].grid(True, alpha=0.3)

    fig.tight_layout()
    fig.savefig(output, dpi=150)
    plt.close(fig)
    return output
