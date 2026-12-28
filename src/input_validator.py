
REQUIRED_FIELDS = [
    "case_id",
    "intent",
    "requested_action",
    "role",
    "expected_decision"
]

VALID_ROLES = ["agent", "owner", "requester"]

VALID_ACTIONS = [
    "read ticket",
    "change plan",
    "delete account"
]


def validate_input(data):

    errors = []

    # Check missing or empty fields
    for field in REQUIRED_FIELDS:
        value = data.get(field)

        if value is None or str(value).strip() == "":
            errors.append(f"Missing or empty field: {field}")

    if errors:
        return False, errors

    # Check case ID format
    if not str(data["case_id"]).startswith("CASE-"):
        errors.append("Invalid case_id format")

    # Check role
    if data["role"].strip().lower() not in VALID_ROLES:
        errors.append("Invalid role")

    # Check requested action
    if data["requested_action"].strip().lower() not in VALID_ACTIONS:
        errors.append("Invalid requested_action")

    if errors:
        return False, errors

    return True, ["Input validation successful"]
