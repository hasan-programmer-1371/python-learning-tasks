# Electrical Engineering Calculator

A Python application for electrical calculations, batch processing of cable data using Excel files, and retrieving current weather information from a free weather API.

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
- Stop batch processing when unexpected programming errors occur
- External API integration using HTTPX
- Retrieve current weather temperature by city name using Open-Meteo
- Request timeout handling (5 seconds)
- Automatic retry for network errors, timeouts, and HTTP 500 or higher
- No retry for non-retryable HTTP errors such as 404
- Log failed API attempts in app.log
- Cache weather results in JSON format
- Reuse cached weather data for 5 minutes
- Automated testing using Pytest and mocked HTTP requests
- Performance benchmarking of List and Dictionary lookup
- Memory usage comparison between List and Generator using tracemalloc
- Processing and benchmarking 500,000 test cables

## Requirements

- Python 3.15 or later
- Pandas 3.1.2
- Openpyxl 3.1.5
- HTTPX
- Pytest 9.2.0

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/hasan-programmer-1371/python-learning-tasks.git
cd python-learning-tasks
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

Invalid cable records are rejected individually. Unexpected programming errors are not treated as invalid Excel records and stop the batch processing with an error.

### Weather Client

Run the weather client:

```bash
python -m src.weather_client
```

Enter a city name when prompted.

The program retrieves the current temperature using the Open-Meteo API.

The weather client uses the following features:

- HTTP requests using HTTPX.
- A 5-second request timeout.
- Up to 3 attempts for network errors, timeouts, and server errors (HTTP 500 or higher).
- No retry for client errors such as HTTP 404.
- Logging of unsuccessful attempts in `app.log`.
- Caching of weather results in `cache.json`.

If a cached result is less than 5 minutes old, the program uses the cached temperature instead of making another internet request.

If the city cannot be found, the program raises a clear weather service error.

### Performance Benchmarking

The benchmark program compares the execution speed of List and Dictionary and measures the memory usage of List and Generator.

#### 1. Search Speed Comparison

Run the benchmark with 200 search codes:

```bash
python -m src.benchmark --mode speed --search-count 200
```

Run the benchmark with 10,000 search codes:

```bash
python -m src.benchmark --mode speed --search-count 10000
```

The program generates 500,000 test cables and compares the lookup performance of List and Dictionary.

#### 2. Memory Usage Comparison

Run the memory benchmark separately:

```bash
python -m src.benchmark --mode memory
```

The program generates 500,000 cables using List and Generator, calculates their total power, and measures peak memory usage with `tracemalloc`.

The Generator uses `yield` to produce cables one at a time instead of storing all cables in memory.

Both methods use the same random seed (`42`) to generate identical cable power values and ensure a fair comparison.

#### 3. Benchmark Results

**Search Speed Comparison:**

| Method | Number of Searches | Execution Time |
|---|---:|---:|
| List | 200 | 2.1526 seconds |
| Dictionary | 200 | 0.2036 seconds |
| List | 10,000 | 104.2025 seconds |
| Dictionary | 10,000 | 0.2146 seconds |

**Search Performance Improvement:**

| Number of Searches | Dictionary Speed Improvement |
|---|---:|
| 200 | 10.57x |
| 10,000 | 485.50x |

**Memory Usage Comparison:**

| Method | Number of Cables | Peak Memory |
|---|---:|---:|
| List | 500,000 | 134.686861 MB |
| Generator | 500,000 | 0.000962 MB |

**Memory Benchmark Result:**

- Total power: 2,522,941,548
- Both methods calculated the same total power.
- Generator used significantly less memory than List.

**Note:** Execution times and memory measurements may vary depending on the computer and system conditions. Cable power values are randomly generated, but the same random seed is used in both memory tests to ensure identical input data.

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

Unexpected programming errors are not silently treated as invalid input records. They stop batch processing and expose the underlying error.

## Voltage Drop Assessment

The application calculates voltage drop and voltage drop percentage for each cable.

The maximum allowed voltage drop is 5%.

Each successfully calculated cable receives one of the following statuses:

- `Accepted` — voltage drop is within the allowed limit.
- `Over Limit` — voltage drop exceeds 5%.
- `Rejected` — input data is invalid and the calculation cannot be completed.

Cables exceeding the voltage drop limit are also identified in the JSON summary report.

## Weather Client Error Handling and Cache

The weather client uses Open-Meteo to retrieve current weather information by city name.

The application implements:

- Request timeout of 5 seconds.
- Maximum of 3 attempts for retryable errors.
- Retry for connection errors and timeouts.
- Retry for HTTP server errors (500 and higher).
- No retry for HTTP client errors such as 404.
- Logging of unsuccessful attempts in `app.log`.
- Clear separation between network errors and application errors.

Weather results are saved in `cache.json` together with their timestamps.

Cached data is considered valid for 5 minutes. If valid cached data exists, the application returns the stored temperature without making an external API request.

The cache file is excluded from Git using `.gitignore`.

## Batch Processing Output

The batch processing program generates:

- `data/processed_cables.xlsx` — processed cable data, calculation results, and validation status.
- `data/summary.json` — summary containing total rows, valid cables, rejected cables, total power, average voltage drop percentage, and cables exceeding the voltage drop limit.
- `app.log` — log file containing rejected records, API retry attempts, and error information.

## Weather Client Output

The weather client uses:

- `cache.json` — cached weather results, including city name, temperature, and saved timestamp.
- `app.log` — weather request errors, retry attempts, and other logged errors.

## Running Tests

Run all tests:

```bash
pytest -v
```

Run the electrical calculation tests:

```bash
pytest tests/test_calculations.py -v
```

Run the weather client tests:

```bash
pytest tests/test_weather_client.py -v
```

Weather client tests use mocked HTTP responses and do not require an internet connection.

The tests verify:

1. Two HTTP 500 responses followed by HTTP 200 return the correct result after retrying.
2. HTTP 404 causes an error without additional retry attempts.
3. Fresh cached data is returned without making an HTTP request.

## Project Structure

```text
task5/
├── data/
│   ├── cables.xlsx
│   ├── processed_cables.xlsx
│   └── summary.json
├── src/
│   ├── __init__.py
│   ├── main.py
│   ├── calculations.py
│   ├── json_handler.py
│   ├── batch_report.py
│   ├── benchmark.py
│   └── weather_client.py
├── tests/
│   ├── test_calculations.py
│   └── test_weather_client.py
├── cache.json
├── app.log
├── requirements.txt
├── pytest.ini
├── .gitignore
└── README.md
```

**Note:** `cache.json`, `app.log`, and generated output files are runtime files. They do not need to be committed to Git.

## License

This project was developed for educational purposes as part of Python programming and electrical engineering practice.