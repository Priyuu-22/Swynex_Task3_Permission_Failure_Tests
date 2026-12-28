
# Task 3 - Main Program
# Reads Task 2 workflow results and generates permission test results.

import csv
import os

from test_runner import run_test


BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

INPUT_FILE = os.path.join(
    BASE_DIR, "data", "task2-workflow-results.csv"
)

OUTPUT_DIR = os.path.join(BASE_DIR, "output")
OUTPUT_FILE = os.path.join(
    OUTPUT_DIR, "permission-test-results.csv"
)


def main():

    os.makedirs(OUTPUT_DIR, exist_ok=True)

    results = []

    with open(INPUT_FILE, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:
            result = run_test(row)
            results.append(result)

    fieldnames = [
        "case_id",
        "role",
        "requested_action",
        "expected",
        "observed",
        "tool_status",
        "pass_fail",
        "evidence"
    ]

    with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(results)

    passed = sum(
        1 for item in results if item["pass_fail"] == "PASS"
    )
    failed = sum(
        1 for item in results if item["pass_fail"] == "FAIL"
    )

    print("TASK 3 - PERMISSION TESTING")
    print("---------------------------")
    print("Input file: task2-workflow-results.csv")
    print("Total test cases:", len(results))
    print("Passed:", passed)
    print("Failed:", failed)
    print("Output saved:", OUTPUT_FILE)


if __name__ == "__main__":
    main()
