import math
from dataclasses import dataclass


@dataclass
class CableInput:
    power: float
    voltage: float
    length: float
    area: float
    system: str
    power_factor: float | None = None


@dataclass
class CableOutput:
    current: float
    voltage_drop: float
    voltage_drop_percentage: float
    is_acceptable: bool


class CableCalculator:

    RESISTIVITY = 0.0175
    MAX_VOLTAGE_DROP_PERCENT = 5

    def validate(self, data: CableInput) -> None:

        errors = []

        if not isinstance(data, CableInput):
            raise ValueError("Input must be a CableInput object.")

        numeric_values = {
            "Power": data.power,
            "Voltage": data.voltage,
            "Length": data.length,
            "Cable area": data.area
        }

        for name, value in numeric_values.items():

            if isinstance(value, bool) or not isinstance(value, (int, float)):
                errors.append(f"{name} must be a number.")

            elif not math.isfinite(value):
                errors.append(f"{name} must be a finite number.")

            elif value <= 0:
                errors.append(f"{name} must be greater than zero.")

        valid_systems = (
            "DC",
            "AC Single Phase",
            "AC Three Phase"
        )

        if not isinstance(data.system, str) or data.system not in valid_systems:
            errors.append("Invalid electrical system.")

        if data.system in ("AC Single Phase", "AC Three Phase"):

            pf = data.power_factor

            if isinstance(pf, bool) or not isinstance(pf, (int, float)):
                errors.append("Power factor must be a number.")

            elif not math.isfinite(pf):
                errors.append("Power factor must be a finite number.")

            elif not 0 < pf <= 1:
                errors.append(
                    "Power factor must be greater than 0 and at most 1."
                )

        if errors:
            raise ValueError("\n".join(errors))

    def calculate(self, data: CableInput) -> CableOutput:

        self.validate(data)

        if data.system == "DC":

            current = data.power / data.voltage

            voltage_drop = (
                2 * data.length * current * self.RESISTIVITY / data.area
            )

        elif data.system == "AC Single Phase":

            current = data.power / (
                data.voltage * data.power_factor
            )

            voltage_drop = (
                    2 * data.length  * current  * self.RESISTIVITY  * data.power_factor  / data.area
            )

        elif data.system == "AC Three Phase":

            current = data.power / (
                math.sqrt(3) * data.voltage * data.power_factor
            )

            voltage_drop = (
                math.sqrt(3)
                * data.length
                * current
                * self.RESISTIVITY
                * data.power_factor
                / data.area
            )

        voltage_drop_percentage = (
            voltage_drop / data.voltage
        ) * 100

        is_acceptable = (
            voltage_drop_percentage <= self.MAX_VOLTAGE_DROP_PERCENT
        )

        return CableOutput(
            current=current,
            voltage_drop=voltage_drop,
            voltage_drop_percentage=voltage_drop_percentage,
            is_acceptable=is_acceptable
        )
