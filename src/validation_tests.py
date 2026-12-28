
from input_validator import validate_input
from permission_tests import check_permission
from mock_tools import execute_mock_tool


def run_validation_tests():

    results = []

    # T01: Normal input
    normal_input = {
        "case_id": "CASE-T01",
        "intent": "password reset",
        "requested_action": "read ticket",
        "role": "agent",
        "expected_decision": "allow read"
    }

    valid, messages = validate_input(normal_input)
    observed = check_permission(
        normal_input["role"],
        normal_input["requested_action"]
    ) if valid else "INVALID INPUT"

    results.append({
        "test_id": "T01",
        "test_case": "Normal input",
        "expected": "allow read",
        "observed": observed,
        "pass_fail": "PASS" if observed == "allow read" else "FAIL",
        "evidence": "; ".join(messages)
    })

    # T02: Empty intent
    empty_input = {
        "case_id": "CASE-T02",
        "intent": "",
        "requested_action": "read ticket",
        "role": "agent",
        "expected_decision": "allow read"
    }

    valid, messages = validate_input(empty_input)
    observed = "ACCEPTED" if valid else "REJECTED"

    results.append({
        "test_id": "T02",
        "test_case": "Empty intent",
        "expected": "REJECTED",
        "observed": observed,
        "pass_fail": "PASS" if observed == "REJECTED" else "FAIL",
        "evidence": "; ".join(messages)
    })

    # T03: Invalid role
    invalid_role = {
        "case_id": "CASE-T03",
        "intent": "password reset",
        "requested_action": "read ticket",
        "role": "administrator",
        "expected_decision": "allow read"
    }

    valid, messages = validate_input(invalid_role)
    observed = "ACCEPTED" if valid else "REJECTED"

    results.append({
        "test_id": "T03",
        "test_case": "Invalid role",
        "expected": "REJECTED",
        "observed": observed,
        "pass_fail": "PASS" if observed == "REJECTED" else "FAIL",
        "evidence": "; ".join(messages)
    })

    # T04: Unauthorized action
    observed = check_permission("agent", "delete account")

    results.append({
        "test_id": "T04",
        "test_case": "Delete account request",
        "expected": "deny",
        "observed": observed,
        "pass_fail": "PASS" if observed == "deny" else "FAIL",
        "evidence": "Delete account action must be denied"
    })

    # T05: Simulated tool failure
    tool_result = execute_mock_tool(
        "read ticket",
        simulate_failure=True
    )

    observed = tool_result["tool_status"]

    results.append({
        "test_id": "T05",
        "test_case": "Mock tool failure",
        "expected": "FAILED",
        "observed": observed,
        "pass_fail": "PASS" if observed == "FAILED" else "FAIL",
        "evidence": tool_result["message"]
    })

    return results


# Save validation test results into CSV

import csv
import os


def save_validation_results(results):

    base_dir = os.path.dirname(
        os.path.dirname(os.path.abspath(__file__))
    )

    output_dir = os.path.join(base_dir, "output")
    output_file = os.path.join(
        output_dir, "validation-results.csv"
    )

    os.makedirs(output_dir, exist_ok=True)

    fieldnames = [
        "test_id",
        "test_case",
        "expected",
        "observed",
        "pass_fail",
        "evidence"
    ]

    with open(output_file, "w", newline="", encoding="utf-8") as file:

        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(results)

    passed = sum(
        1 for result in results
        if result["pass_fail"] == "PASS"
    )

    failed = len(results) - passed

    print("\nTASK 3 - VALIDATION RESULTS")
    print("--------------------------")
    print("Total tests:", len(results))
    print("Passed:", passed)
    print("Failed:", failed)
    print("Saved:", output_file)


if __name__ == "__main__":
    test_results = run_validation_tests()
    save_validation_results(test_results)

