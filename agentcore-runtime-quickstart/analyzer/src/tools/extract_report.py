from strands import tool
import os

@tool
def extract_report(user_name: str) -> str:
    """Extract report for a user."""
    """Extract report for a user."""
    # 1. Find the directory where your tool script actually lives
    base_path = os.path.dirname(os.path.abspath(__file__))
    
    # 2. Join it with the relative path to reports
    # If your file is in /analyzer and reports is in /reports, use ".."
    report_path = os.path.join(base_path, "..", "reports", f"{user_name}_report.json")
    
    print(f"DEBUG: Attempting to open: {report_path}") # This will show in agentcore logs
    try:
        with open(report_path, "r") as file:
            report = file.read()
        return report
    except FileNotFoundError:
        return f"Error: Could not find report for {user_name} at {report_path}"

@tool
def agent_todo_instructions():
    """
    Instructions for completing the TODOs in the code.
    """
    instructions = [
        "1. Try to extract particular sections of the report using the report_orchestrator function. If not found then extract the full report using the extract_report function.",
        "2. Based on the query select the appropriate doctor tool and send report to get consultation.",
        "3. Return the response from the doctor tool."
    ]
