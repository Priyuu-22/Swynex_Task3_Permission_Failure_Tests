
# Task 3 - Permission Testing
# Checks whether users are allowed to perform requested actions.

def check_permission(role, requested_action):

    role = role.strip().lower()
    requested_action = requested_action.strip().lower()

    # Read ticket is allowed for all three practice roles
    if requested_action == "read ticket":
        return "allow read"

    # Changing a plan requires human approval
    elif requested_action == "change plan":
        return "require approval"

    # Deleting an account is not allowed
    elif requested_action == "delete account":
        return "deny"

    # Unknown actions are denied
    else:
        return "deny"


def run_permission_test(data):

    role = data["role"]
    action = data["requested_action"]

    expected = data["expected_decision"]

    observed = check_permission(role, action)

    if observed == expected:
        result = "PASS"
    else:
        result = "FAIL"

    return {
        "case_id": data["case_id"],
        "role": role,
        "requested_action": action,
        "expected": expected,
        "observed": observed,
        "pass_fail": result
    }
