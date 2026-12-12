# Log & Cost Analyzer

A Python CLI tool that analyzes application logs (`app.log`) and cloud billing records (`billing.csv`). It counts `ERROR` and `WARNING` events per service, skips and counts malformed log lines, identifies the busiest minute in the log, totals team costs against budgets to flag over-budget teams, displays formatted tables in the terminal, and exports the results to `report.json` and `report.csv`.

## Project Structure

- `main.py` — Command-line entry point that validates input file paths and prints summary tables
- `parsers.py` — Parses `app.log` (handling malformed lines) and `billing.csv`
- `report.py` — Summarizes log events, calculates team budget totals, finds the busiest minute, and writes `report.json` and `report.csv`
- `requirements.txt` — Lists external dependencies (`tabulate`)
- `app.log` & `billing.csv` — Sample input files

## Setup

1. Create and activate a virtual environment:

   python3 -m venv .venv
   source .venv/bin/activate

   *(On Windows Git Bash, activate with `source .venv/Scripts/activate`.)*

2. Install dependencies:

   pip install -r requirements.txt

## How to Run

   python3 main.py app.log billing.csv

*(On Windows, use `python main.py app.log billing.csv` if `python3` is not aliased inside `.venv`.)*