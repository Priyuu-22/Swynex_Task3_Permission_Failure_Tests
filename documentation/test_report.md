
# Task 3 - Permission and Failure Testing Report

## 1. Project Overview

This project tests a simulated support triage agent.
The objective is to identify unauthorized actions,
invalid inputs and mock tool failures.

All data used in this project is fictional practice data.

## 2. Tools and Technologies

- Python 3
- Visual Studio Code
- CSV files
- JSON files
- Python csv module

## 3. Input Files

- practice-data.csv
- practice-data.json
- data-dictionary.csv
- validation-template.csv
- working-data.csv
- task2-workflow-results.csv

## 4. Testing Performed

### Baseline Testing
Processed 24 practice records and compared expected
permission decisions with observed decisions.

### Additional Validation Testing
- T01: Normal input
- T02: Empty intent
- T03: Invalid role
- T04: Delete account request
- T05: Simulated mock tool failure

## 5. Results

Baseline tests: 24
Validation tests: 5

Validation results were generated in:
output/validation-results.csv

Baseline results were generated in:
output/permission-test-results.csv

## 6. Assumptions

- All practice records are synthetic.
- Read ticket is allowed.
- Change plan requires human approval.
- Delete account is denied.
- Mock tools do not access real systems.
- Invalid roles and missing fields are rejected.

## 7. Limitations

- No real customer accounts are connected.
- Tool failures are simulated locally.
- No production permissions are modified.
- This is a basic testing demonstration.

## 8. Reproduction Steps

1. Install Python 3.
2. Open the project in VS Code.
3. Run: python src/main.py
4. Run: python src/validation_tests.py
5. Check the generated CSV files in output/.
