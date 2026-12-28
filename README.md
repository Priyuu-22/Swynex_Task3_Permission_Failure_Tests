
# Swynex Task 3 - Permission and Failure Testing

## Project Description

This project demonstrates permission testing and failure
handling for a simulated support triage agent.

It tests unauthorized actions, invalid inputs and
simulated mock tool failures using synthetic data.

## Project Structure

```text
Swynex_Task3_Permission_Failure_Tests/
│
├── data/
│   ├── practice-data.csv
│   ├── practice-data.json
│   ├── data-dictionary.csv
│   ├── validation-template.csv
│   ├── working-data.csv
│   └── task2-workflow-results.csv
│
├── src/
│   ├── main.py
│   ├── input_validator.py
│   ├── permission_tests.py
│   ├── mock_tools.py
│   ├── test_runner.py
│   └── validation_tests.py
│
├── output/
│   ├── permission-test-results.csv
│   └── validation-results.csv
│
├── documentation/
│   ├── test_report.md
│   └── Screenshots/
│
└── README.md
```

## Technologies Used

- Python 3
- Visual Studio Code
- CSV
- JSON

## How to Run

Open the project folder in VS Code.

Run the baseline tests:

```bash
python src/main.py
```

Run additional validation tests:

```bash
python src/validation_tests.py
```

## Test Scenarios

1. Normal input
2. Missing or empty input
3. Invalid role
4. Unauthorized delete account action
5. Simulated mock tool failure

## Output Files

- `permission-test-results.csv`
- `validation-results.csv`

## Safety and Limitations

- All data is fictional and synthetic.
- No real accounts or production systems are accessed.
- Mock tool failures are simulated locally.
- No passwords, API keys or personal information are used.

## Author

Priyanka Kurliye

Agentic AI Development Internship - Task 3
