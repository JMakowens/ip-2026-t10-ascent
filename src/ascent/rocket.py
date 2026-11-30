def burn_time(propellant_mass: float, mass_flow_rate: float) -> float:
    if propellant_mass <= 0:
        raise ValueError(f"propellant mass must be positive, got {propellant_mass}")
    if mass_flow_rate <= 0:
        raise ValueError(f"mass flow rate must be positive, got {mass_flow_rate}")
    return propellant_mass / mass_flow_rate
