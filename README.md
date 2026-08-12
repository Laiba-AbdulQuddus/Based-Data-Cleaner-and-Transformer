# CSV Data Cleaner

A Python-based CSV data cleaning project that performs data quality checks, configurable null handling, duplicate removal, string standardization, data type conversion, and date processing.

## Features

* Loads data from an input CSV file.
* Generates a pre-cleaning quality report containing:

  * Total row count
  * Null count per column
  * Duplicate row count
  * Unique value count for categorical columns
* Handles null values using configurable strategies.
* Removes exact duplicate rows.
* Standardizes string columns by:

  * Removing leading/trailing whitespace
  * Converting text to title case
* Converts columns to their defined data types using a configurable type map.
* Creates a `processed_timestamp` column from the date column.
* Saves the cleaned dataset to `output/output_clean.csv`.
* Saves the quality report to `output/quality_report.txt`.
* Logs each cleaning step to the console using Python's `logging` module.

## Project Structure

```text
project_02_data_cleaner/
│
├── data/
│   └── raw_input.csv
│
├── output/
│   ├── output_clean.csv
│   └── quality_report.txt
│
├── cleaner.py
├── config.py
└── README.md
```

## Configuration

The column data types are defined in `config.py`:

```python
type_map = {
    "record_id": "int",
    "event_date": "date",
    "category": "str",
    "region": "str",
    "sales_amount": "float",
    "quantity": "int",
    "status": "str",
}
```

Null handling is also configured through a dictionary:

```python
null_handle = {
    "numeric": 0,
    "categorical": "UNKNOWN"
}
```

## Input Data

The input CSV should be placed at:

```text
data/raw_input.csv
```

The expected columns are:

```text
record_id
event_date
category
region
sales_amount
quantity
status
```

## Running the Project

From the project directory, run:

```bash
python cleaner.py
```

The program will:

1. Load the raw CSV.
2. Generate the pre-cleaning quality report.
3. Apply the cleaning operations.
4. Log each cleaning step to the console.
5. Generate the cleaned CSV.
6. Generate the quality report.

## Output

### Cleaned Dataset

```text
output/output_clean.csv
```

Contains the cleaned and processed records.

### Quality Report

```text
output/quality_report.txt
```

Contains the pre-cleaning data quality information.

## Technologies

* Python
* Built-in `csv` module
* `datetime`
* `logging`

## Project Purpose

This project demonstrates a basic **data cleaning pipeline in Python** using the built-in `csv` module, with configurable data types and null-handling strategies.
