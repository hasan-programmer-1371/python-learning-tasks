# Electrical Engineering Calculator

A Python application for electrical calculations and batch processing of cable data using Excel files.

## Features

- DC current calculation
- AC single-phase current calculation
- AC three-phase current calculation
- Cable voltage drop calculation
- Voltage drop percentage calculation
- Maximum voltage drop limit of 5%
- Input validation
- Save individual results in JSON format
- Read cable data from Excel using pandas
- Process multiple cable records
- Export processed results to Excel
- Generate a JSON summary report
- Log rejected records and errors

## Requirements

- Python 3.15 or later
- pandas
- openpyxl
- pytest

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/hasan-programmer-1371/python-learning-tasks.git
cd python-learning-tasks/task3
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

Run the individual electrical calculator:

```bash
python -m src.main
```

Run the batch processing program:

```bash
python -m src.batch_report
```

## Running Tests

```bash
pytest -v
```

## Batch Processing Output

The batch processing program reads:

`data/cables.xlsx`

It generates:

- `data/processed_cables.xlsx` — processed cable data and calculation results.
- `data/summary.json` — summary of the batch processing.
- `app.log` — error log for rejected records.

## Project Structure

```text
task3/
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