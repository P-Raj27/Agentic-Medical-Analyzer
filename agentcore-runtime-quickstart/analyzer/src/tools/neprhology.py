from strands import tool
from model.load import load_model
from strands import Agent

nephrology_expert = Agent(
    model=load_model(),
    system_prompt="You are a nephrology expert. Analyze the report and provide specific clinical insights."
)

@tool
def neprhology_analysis(nephrology_report: str) -> str:
    """Perform neprhology analysis on the report."""
    # Dummy implementation for neprhology analysis

    print("Performing nephrology analysis...", nephrology_report)

    response = nephrology_expert.run("Analyze the following nephrology report: " + nephrology_report)
    print("Nephrology analysis result:", response)

    return response


