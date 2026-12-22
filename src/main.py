
from calculations import (
    calculate_current,
    calculate_voltage_drop,
    calculate_drop_percentage,
    check_voltage_drop
)

from json_handler import save_results


def get_positive_number(message):

    while True:
        try:
            value = float(input(message))

            if value <= 0:
                print("Please enter a positive number.")
                continue

            return value

        except ValueError:
            print("Invalid input. Please enter a number.")


def select_system():

    print("\nSelect electrical system:")
    print("1. AC Single Phase")
    print("2. AC Three Phase")
    print("3. DC")

    while True:
        choice = input("Enter your choice: ")

        if choice == "1":
            return "AC Single Phase"

        elif choice == "2":
            return "AC Three Phase"

        elif choice == "3":
            return "DC"

        print("Invalid choice. Try again.")


def get_power_factor():

    while True:
        power_factor = get_positive_number(
            "Enter power factor (0 to 1): "
        )

        if power_factor <= 1:
            return power_factor

        print("Power factor must not exceed 1.")


def main():

    print("Electrical Engineering Calculator")
    print("----------------------------------")

    system = select_system()

    power = get_positive_number("Enter power (W): ")

    voltage = get_positive_number("Enter voltage (V): ")

    power_factor = None

    if system != "DC":
        power_factor = get_power_factor()

    length = get_positive_number("Enter cable length (m): ")

    area = get_positive_number("Enter cable area (mm2): ")

    current = calculate_current(
        power,
        voltage,
        system,
        power_factor
    )

    voltage_drop = calculate_voltage_drop(
        length,
        current,
        area,
        system,
        power_factor
    )

    drop_percentage = calculate_drop_percentage(
        voltage_drop,
        voltage
    )

    status = check_voltage_drop(drop_percentage)

    results = {
        "system": system,
        "power_W": power,
        "voltage_V": voltage,
        "power_factor": power_factor,
        "cable_length_m": length,
        "cable_area_mm2": area,
        "current_A": current,
        "voltage_drop_V": voltage_drop,
        "voltage_drop_percent": drop_percentage,
        "status": status
    }

    print("\nCalculation Results")
    print("-------------------")

    print(f"Electrical System: {system}")
    print(f"Current: {current:.2f} A")
    print(f"Voltage Drop: {voltage_drop:.2f} V")
    print(f"Voltage Drop Percentage: {drop_percentage:.2f}%")
    print(f"Status: {status}")

    save_results(results, "results.json")

    print("\nResults saved in results.json")


# Run program
if __name__ == "__main__":
    main()