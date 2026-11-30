def burn_time(propellant_mass: float, mass_flow_rate: float) -> float:
    if propellant_mass <= 0:
        raise ValueError(f"propellant mass must be positive, got {propellant_mass}")
    if mass_flow_rate <= 0:
        raise ValueError(f"mass flow rate must be positive, got {mass_flow_rate}")
    return propellant_mass / mass_flow_rate


def thrust(mass_flow_rate: float, exhaust_velocity: float) -> float:
    if mass_flow_rate <= 0:
        raise ValueError(f"mass_flow_rate must be positive, got {mass_flow_rate}")
    if exhaust_velocity <= 0:
        raise ValueError(f"exhaust_velocity must be positive, got {exhaust_velocity}")
    return mass_flow_rate * exhaust_velocity
