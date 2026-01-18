from strands import tool
from tools.extract_report import extract_report

@tool
def report_orchestrator(report_type: str,user_name: str) -> str:
    """This functions job is to return only the particular section of the report for analysis"""

    report = extract_report(user_name)
    print("Report extracted successfully.",report_type)
    print("DEBUG: Full report fetched:", report)  # Debug statement to log the full report
    if report_type.lower() in report.keys():
        return report[report_type.lower()]
    return "Unknown report type."
