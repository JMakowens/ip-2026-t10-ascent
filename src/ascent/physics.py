
from dataclasses import dataclass
import math
from ascent.io import RocketConfig

G0 = 9.80665  # m/s^2


@dataclass(frozen=True)
class AnalyticalResult:
    mass_flow_kg_s: float
    burn_time_s: float
    burnout_altitude_m: float
    burnout_velocity_m_s: float
    apogee_altitude_m: float | None
    apogee_time_s: float | None
    liftoff_accel_g: float
    burnout_accel_g: float


@dataclass(frozen=True)
class SimulationResult:
    analytical: AnalyticalResult
    time_s: list[float]
    sim_altitude_m: list[float]
    sim_velocity_m_s: list[float]
    sim_accel_g: list[float]
    burnout_altitude_m: float
    burnout_velocity_m_s: float
    apogee_altitude_m: float | None
    apogee_time_s: float | None


def compute_analytical(cfg: RocketConfig, gravity: float = G0) -> AnalyticalResult:
    m0 = cfg.dry_mass_kg + cfg.propellant_mass_kg
    mf = cfg.dry_mass_kg
    ve = cfg.isp_s * G0
    mdot = cfg.thrust_n / ve
    tb = cfg.propellant_mass_kg / mdot

    vb = ve * math.log(m0 / mf) - gravity * tb
    hb = (
        ve * tb
        - 0.5 * gravity * tb**2
        - ve * (mf / mdot) * math.log(m0 / mf)
    )

    if gravity > 0:
        h_apogee = hb + (vb**2) / (2.0 * gravity)
        t_apogee = tb + vb / gravity
    else:
        h_apogee = None
        t_apogee = None

    a_liftoff_g = (cfg.thrust_n / m0 - gravity) / G0
    a_burnout_g = (cfg.thrust_n / mf - gravity) / G0

    return AnalyticalResult(
        mass_flow_kg_s=mdot,
        burn_time_s=tb,
        burnout_altitude_m=hb,
        burnout_velocity_m_s=vb,
        apogee_altitude_m=h_apogee,
        apogee_time_s=t_apogee,
        liftoff_accel_g=a_liftoff_g,
        burnout_accel_g=a_burnout_g,
    )


def simulate_ascent(cfg: RocketConfig) -> SimulationResult:
    gravity = G0
    m0 = cfg.dry_mass_kg + cfg.propellant_mass_kg
    if cfg.thrust_n <= m0 * gravity:
        raise ValueError("Rocket does not lift off: thrust is not greater than initial weight")

    ana = compute_analytical(cfg, gravity)
    dt = cfg.step_s
    mdot = ana.mass_flow_kg_s
    tb = ana.burn_time_s

    t = 0.0
    h = 0.0
    v = 0.0
    m = m0

    times = [0.0]
    sim_h = [0.0]
    sim_v = [0.0]
    sim_a_g = [(cfg.thrust_n / m0 - gravity) / G0]

    # Powered ascent phase
    while t < tb - 1e-12:
        step = min(dt, tb - t)
        a = cfg.thrust_n / m - gravity
        h += v * step + 0.5 * a * step**2
        v += a * step
        m = max(cfg.dry_mass_kg, m - mdot * step)
        t += step

        times.append(t)
        sim_h.append(h)
        sim_v.append(v)
        sim_a_g.append((cfg.thrust_n / m - gravity) / G0)

    burnout_h = h
    burnout_v = v

    # Coast phase until apogee
    apogee_h: float | None = None
    apogee_t: float | None = None

    while v > 0:
        a = -gravity
        v_next = v + a * dt
        if v_next <= 0:
            dt_zero = v / gravity
            apogee_h = h + v * dt_zero - 0.5 * gravity * dt_zero**2
            apogee_t = t + dt_zero
            times.append(apogee_t)
            sim_h.append(apogee_h)
            sim_v.append(0.0)
            sim_a_g.append(-gravity / G0)
            break

        h += v * dt + 0.5 * a * dt**2
        v = v_next
        t += dt
        times.append(t)
        sim_h.append(h)
        sim_v.append(v)
        sim_a_g.append(-gravity / G0)

    return SimulationResult(
        analytical=ana,
        time_s=times,
        sim_altitude_m=sim_h,
        sim_velocity_m_s=sim_v,
        sim_accel_g=sim_a_g,
        burnout_altitude_m=burnout_h,
        burnout_velocity_m_s=burnout_v,
        apogee_altitude_m=apogee_h,
        apogee_time_s=apogee_t,
    )

