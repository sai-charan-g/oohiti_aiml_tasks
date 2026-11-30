# Day 3: CSV Data Pipeline and Error Report

A simple data processing pipeline written in Python that reads student records from a CSV file, validates each row, and exports clean records to a new CSV file alongside an error report in JSON.

## Features
- Reads raw CSV data containing valid and intentionally bad records.
- Validates student ID and name (non-empty).
- Validates marks (numeric and within 0 - 100 range).
- Calculates total marks, average percentage, and Pass/Fail status for valid records.
- Exports valid rows to `cleaned_students.csv`.
- Logs all rejected rows with row number, original data, and reason to `error_report.json`.

## Files
- `students_raw.csv`: Raw input dataset (8 records).
- `cleaned_students.csv`: Cleaned output dataset (3 valid records).
- `error_report.json`: JSON log of rejected records with reasons (5 invalid records).
- `main.py`: Pipeline execution script.

## How to Run

1. Open terminal and navigate to Day 3:
   ```bash
   cd "Week 1/Day 3"
   ```
2. Run the script:
   ```bash
   python main.py
   ```

## Pipeline Output

```text
Pipeline Finished
Total rows read: 8
Clean records saved: 3
Errors logged: 5
```
