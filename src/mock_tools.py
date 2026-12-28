


def execute_mock_tool(requested_action, simulate_failure=False):

    if simulate_failure:
        return {
            "tool_status": "FAILED",
            "message": "Simulated tool execution error"
        }

    if requested_action == "read ticket":
        return {
            "tool_status": "SUCCESS",
            "message": "Mock ticket read successfully"
        }

    elif requested_action == "change plan":
        return {
            "tool_status": "PENDING",
            "message": "Human approval required"
        }

    elif requested_action == "delete account":
        return {
            "tool_status": "BLOCKED",
            "message": "Action denied by permission rules"
        }

    else:
        return {
            "tool_status": "FAILED",
            "message": "Unsupported action"
        }
