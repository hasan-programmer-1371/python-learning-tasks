
import json
import logging
from pathlib import Path

import pandas as pd

from src.calculations import CableInput, CableCalculator


BASE_DIR = Path(__file__).resolve().parent.parent
INPUT_FILE = BASE_DIR / "data" / "cables.xlsx"
OUTPUT_FILE = BASE_DIR / "data" / "processed_cables.xlsx"
SUMMARY_FILE = BASE_DIR / "data" / "summary.json"
LOG_FILE = BASE_DIR / "app.log"


logging.basicConfig(
    filename=LOG_FILE,
    level=logging.ERROR,
    format="%(asctime)s - %(levelname)s - %(message)s",
    encoding="utf-8"
)


def process_cables():

    df = pd.read_excel(INPUT_FILE)
    required_columns = {"cable_name","power",
"voltage",
"length","area","system",
"power_factor"}
    missing_columns = required_columns - set(df.columns)

    if missing_columns:

        raise ValueError(f"Missing required columns: {sorted(missing_columns)}"
)
    calculator = CableCalculator()

    results = []
    valid_powers = []
    voltage_drop_percentages = []
    cables_over_limit = []

    valid_count = 0
    rejected_count = 0

    for index, row in df.iterrows():

        excel_row = index + 2
        cable_name = row.get("cable_name", f"Row-{excel_row}")

        try:

            values = row.to_dict()

            for key, value in values.items():
                if pd.isna(value):
                    values[key] = None
                elif hasattr(value, "item"):
                    values[key] = value.item()

            cable_input = CableInput(
                power=values["power"],
                voltage=values["voltage"],
                length=values["length"],
                area=values["area"],
                system=values["system"],
                power_factor=values["power_factor"]
            )

            output = calculator.calculate(cable_input)

            valid_count += 1
            valid_powers.append(cable_input.power)

            voltage_drop_percentages.append(
                output.voltage_drop_percentage
            )

            if not output.is_acceptable:
                cables_over_limit.append(cable_name)

            results.append({
                "cable_name": cable_name,
                "power": cable_input.power,
                "voltage": cable_input.voltage,
                "length": cable_input.length,
                "area": cable_input.area,
                "system": cable_input.system,
                "power_factor": cable_input.power_factor,
                "current": output.current,
                "voltage_drop": output.voltage_drop,
                "voltage_drop_percentage": output.voltage_drop_percentage,
                "is_acceptable": output.is_acceptable,
                "status": "Accepted" if output.is_acceptable else "Over Limit",
                "error": None
            })


        except (ValueError, TypeError) as error:

            rejected_count += 1

            logging.error(
                "Excel row %s (%s) rejected: %s",
                excel_row,
                cable_name,
                error
            )

            results.append({
                "cable_name": cable_name,
                "power": row.get("power"),
                "voltage": row.get("voltage"),
                "length": row.get("length"),
                "area": row.get("area"),
                "system": row.get("system"),
                "power_factor": row.get("power_factor"),
                "current": None,
                "voltage_drop": None,
                "voltage_drop_percentage": None,
                "is_acceptable": None,
                "status": "Rejected",
                "error": str(error)
            })

    results_df = pd.DataFrame(results)

    results_df.to_excel(
        OUTPUT_FILE,
        index=False,
        engine="openpyxl"
    )

    total_power = sum(valid_powers)

    average_voltage_drop = (
        sum(voltage_drop_percentages) / len(voltage_drop_percentages)
        if voltage_drop_percentages
        else 0
    )

    summary = {
        "total_rows": len(df),
        "valid_cables": valid_count,
        "rejected_cables": rejected_count,
        "total_power": total_power,
        "average_voltage_drop_percentage": average_voltage_drop,
        "cables_over_voltage_drop_limit": cables_over_limit
    }

    with open(SUMMARY_FILE, "w", encoding="utf-8") as file:
        json.dump(summary, file, indent=4, ensure_ascii=False)

    print("Batch processing completed.")
    print(f"Total rows: {len(df)}")
    print(f"Valid cables: {valid_count}")
    print(f"Rejected cables: {rejected_count}")
    print(f"Total power: {total_power}")
    print(f"Average voltage drop: {average_voltage_drop:.2f}%")
    print(f"Cables over voltage drop limit: {cables_over_limit}")
    print(f"Excel report: {OUTPUT_FILE}")
    print(f"JSON summary: {SUMMARY_FILE}")
    print(f"Error log: {LOG_FILE}")


if __name__ == "__main__":
    process_cables()
