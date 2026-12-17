
import math


# Electrical constants
RESISTIVITY = 0.0175
MAX_VOLTAGE_DROP_PERCENT = 5


# Calculate current
def calculate_current(power, voltage, system, power_factor=None):

    if system == "DC":
        current = power / voltage

    elif system == "AC Single Phase":
        current = power / (voltage * power_factor)

    elif system == "AC Three Phase":
        current = power / (
            math.sqrt(3) * voltage * power_factor
        )

    else:
        raise ValueError("Invalid electrical system.")

    return current


# Calculate cable voltage drop
def calculate_voltage_drop(length, current, area, system, power_factor=None):

    if system in ("DC", "AC Single Phase"):

        drop = ( 2 * length * current * RESISTIVITY / area )

    elif system == "AC Three Phase":

        drop = ( math.sqrt(3) * length * current * RESISTIVITY * power_factor / area )

    else:
        raise ValueError("Invalid electrical system.")

    return drop


# Calculate voltage drop percentage
def calculate_drop_percentage(drop, voltage):

    return (drop / voltage) * 100


# Check voltage drop limit
def check_voltage_drop(drop_percentage):

    if drop_percentage <= MAX_VOLTAGE_DROP_PERCENT:
        return "ACCEPTABLE"

    return "WARNING: Voltage drop exceeds 5%."