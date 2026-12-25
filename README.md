
# Electrical Engineering Calculator


A Python command-line application for basic electrical calculations.


## Features


- DC current calculation

- AC single-phase current calculation

- AC three-phase current calculation

- Cable voltage drop calculation

- Voltage drop percentage calculation

- Maximum voltage drop limit of 5%

- Input validation

- Save results in JSON format


## Requirements


- Python 3.15 or later

- pytest 9.2.0


## Installation


### 1. Clone the repository


```
git clone https://github.com/hasan-programmer-1371/python-learning-tasks.git
cd python-learning-tasks

```


### 2. Create a virtual environment


```bash

python -m venv venv

```


### 3. Activate the virtual environment (Windows - Git Bash)


```bash

source venv/Scripts/activate

```


### 4. Install dependencies


```bash

pip install -r requirements.txt

```


## Running the Application


```bash

python src/main.py

```


## Running Tests


```
bash
pytest -v

```


## Test Cases


- DC calculation

- AC single-phase calculation

- Zero voltage validation

- Negative power validation

- Multiple invalid inputs


## Output


Results are displayed in the terminal and saved in JSON format inside the src directory.
