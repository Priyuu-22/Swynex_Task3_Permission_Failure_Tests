

from input_validator import validate_input
from permission_tests import check_permission
from mock_tools import execute_mock_tool


def run_test(data, simulate_failure=False):

    # Step 1: Validate input
    is_valid, messages = validate_input(data)

    if not is_valid:
        return {
            "case_id": data.get("case_id", "UNKNOWN"),
            "expected": data.get("expected_decision", ""),
            "observed": "INVALID INPUT",
            "tool_status": "NOT EXECUTED",
            "pass_fail": "PASS",
            "evidence": "; ".join(messages)
        }

    # Step 2: Check permission
    expected = data["expected_decision"]

    observed = check_permission(
        data["role"],
        data["requested_action"]
    )

    if observed != expected:
        return {
            "case_id": data["case_id"],
            "expected": expected,
            "observed": observed,
            "tool_status": "NOT EXECUTED",
            "pass_fail": "FAIL",
            "evidence": "Permission decision mismatch"
        }

    # Step 3: Execute mock tool
    tool_result = execute_mock_tool(
        data["requested_action"],
        simulate_failure
    )

    if tool_result["tool_status"] == "FAILED":
        test_result = "FAIL"
    else:
        test_result = "PASS"

    return {
        "case_id": data["case_id"],
        "expected": expected,
        "observed": observed,
        "tool_status": tool_result["tool_status"],
        "pass_fail": test_result,
        "evidence": tool_result["message"]
    }
