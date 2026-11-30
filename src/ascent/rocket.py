def thrust(mass_flow_rate: float, exhaust_velocity: float) -> float:
    if mass_flow_rate <= 0:
        raise ValueError(f"mass_flow_rate must be positive, got {mass_flow_rate}")
    if exhaust_velocity <= 0:
        raise ValueError(f"exhaust_velocity must be positive, got {exhaust_velocity}")
    return mass_flow_rate * exhaust_velocity
