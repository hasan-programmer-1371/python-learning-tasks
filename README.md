# Electrical Engineering Calculator

A Python application for electrical calculations and batch processing of cable data using Excel files.

## Features

- DC current calculation
- AC single-phase current calculation
- AC three-phase current calculation
- Cable voltage drop calculation
- Voltage drop percentage calculation
- Maximum allowed voltage drop limit of 5%
- Identification of cables exceeding the voltage drop limit
- Object-oriented programming using Python classes and dataclasses
- Input validation for individual cable calculations
- Save individual calculation results in JSON format
- Read cable data from Excel using Pandas
- Validate required Excel columns before processing
- Validate cable input data and reject invalid records
- Process multiple cable records
- Identify cables with voltage drop above 5%
- Export processed results to Excel
- Generate a JSON summary report
- Log rejected records and errors
- Unit testing using Pytest

## Requirements

- Python 3.15 or later
- Pandas 3.1.2
- Openpyxl 3.1.5
- Pytest 9.2.0

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/hasan-programmer-1371/python-learning-tasks.git
cd python-learning-tasks/task4
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the virtual environment

For Windows using Git Bash:

```bash
source venv/Scripts/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

## Running the Application

### Individual Cable Calculation

Run the electrical calculator:

```bash
python -m src.main
```

The program calculates:

- Electrical current
- Cable voltage drop
- Voltage drop percentage
- Voltage drop acceptability

Individual calculation results are saved in `results.json`.

### Batch Cable Processing

Run the batch processing program:

```bash
python -m src.batch_report
```

The program reads cable data from Excel, validates the input, performs calculations, and generates reports.

## Input Excel File

The batch processing program reads:

`data/cables.xlsx`

Before processing, the application checks that all required columns exist.

Required columns:

- `cable_name`
- `power`
- `voltage`
- `length`
- `area`
- `system`
- `power_factor`

## Data Validation

The application performs input validation before calculations.

Validation includes:

- Checking required Excel columns before processing.
- Checking missing or invalid values.
- Checking that numeric values are finite and greater than zero.
- Validating electrical system types.
- Checking power factor values for AC systems.
- Validating power, voltage, cable length, and cable cross-sectional area.

Invalid cable records are rejected, and their errors are recorded in the log file.

## Voltage Drop Assessment

The application calculates voltage drop and voltage drop percentage for each cable.

The maximum allowed voltage drop is 5%.

Each successfully calculated cable receives one of the following statuses:

- `Accepted` — voltage drop is within the allowed limit.
- `Over Limit` — voltage drop exceeds 5%.
- `Rejected` — input data is invalid and the calculation cannot be completed.

Cables exceeding the voltage drop limit are also identified in the JSON summary report.

## Batch Processing Output

The batch processing program generates:

- `data/processed_cables.xlsx` — processed cable data, calculation results, and validation status.
- `data/summary.json` — summary containing total rows, valid cables, rejected cables, total power, average voltage drop percentage, and cables exceeding the voltage drop limit.
- `app.log` — log file containing rejected records and error information.

## Running Tests

Run all tests:

```bash
pytest -v
```

Run a specific test file:

```bash
pytest tests/test_calculations.py -v
```

## Project Structure

```text
task4/
├── data/
│   ├── cables.xlsx
│   ├── processed_cables.xlsx
│   └── summary.json
├── src/
│   ├── __init__.py
│   ├── main.py
│   ├── calculations.py
│   ├── json_handler.py
│   └── batch_report.py
├── tests/
│   └── test_calculations.py
├── requirements.txt
├── pytest.ini
└── README.md
```

## License

This project was developed for educational purposes as part of Python programming and electrical engineering practice.