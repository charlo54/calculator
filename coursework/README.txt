Batch Calculator - Description

Arithmetic operations:
Addition
Subtraction
Multiplication
Division

Reads calculations from CSV files in the data folder, processes each calculation and outputs results into a CSV file.

Includes automated testing, CI testing, local Git hook and Docker

Success criteria:
- add, subtract, multiply and divide
- Accept positive and negative numbers
- Accept float numbers
- Remove whitespace from inputs
- Return UNKNOWN_OPERATION for unsupported operations
- Return INVALID_NUMBER when inputs are not numbers
- Return DIVISION_BY_ZERO when divide by zero
- also have the original calculator functions
- CSV output in format row, status, result and error_code.

system requirements:
Python 3.11
pytest
git
docker using podman
bash

Running the Batch Calculator:
normal-
python3 batch_runner.py data/normal.csv results.csv

mixed-
python3 batch_runner.py data/mixed.csv mixed-results.csv

PreCommit Hook-
chmod +x .githooks/precommit
git config core.hooksPath hooks

The hook runs the project's check script before a commit.
A failed test should block the commit.
GitHub Actions runs the checks independently because local hooks can be bypassed or disabled.

smoke test:
podman run --rm -v "$(pwd)/coursework/data:/app/data:Z" localhost/calculator:ci python batch_runner.py data/smoke.csv data/smoke-actual.csv
cat coursework/data/smoke-actual.csv
