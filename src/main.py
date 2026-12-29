from dataclasses import asdict

from src.calculations import CableInput, CableCalculator
from src.json_handler import save_results


def get_number(message):

    while True:
        try:
            return float(input(message))

        except ValueError:
            print("Error: Please enter a valid number.")


def select_system():

    while True:
        print("\nSelect electrical system:")
        print("1. AC Single Phase")
        print("2. AC Three Phase")
        print("3. DC")

        choice = input("Enter your choice: ")

        if choice == "1":
            return "AC Single Phase"

        elif choice == "2":
            return "AC Three Phase"

        elif choice == "3":
            return "DC"

        else:
            print("Error: Please select 1, 2, or 3.")


def main():

    try:
        print("Electrical Cable Calculator")
        print("---------------------------")

        power = get_number("Enter power (W): ")
        voltage = get_number("Enter voltage (V): ")
        length = get_number("Enter cable length (m): ")
        area = get_number("Enter cable cross-sectional area (mm2): ")

        system = select_system()

        power_factor = None

        if system in ("AC Single Phase", "AC Three Phase"):
            power_factor = get_number("Enter power factor: ")

        cable_data = CableInput(
            power=power,
            voltage=voltage,
            length=length,
            area=area,
            system=system,
            power_factor=power_factor
        )

        calculator = CableCalculator()

        result = calculator.calculate(cable_data)

        print("\nCalculation Results")
        print("-------------------")

        print(f"Current: {result.current:.2f} A")
        print(f"Voltage Drop: {result.voltage_drop:.2f} V")
        print(
            f"Voltage Drop Percentage: "
            f"{result.voltage_drop_percentage:.2f}%"
        )

        if result.is_acceptable:
            print("Voltage Drop Acceptable: Yes")
        else:
            print("Voltage Drop Acceptable: No")

        save_results(
            asdict(result),
            "results.json"
        )

        print("\nResults saved successfully.")


    except ValueError as error:

        print("\nInput Errors:")

        print(error)


if __name__ == "__main__":
    main()