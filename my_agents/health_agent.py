from agents import Agent
from my_tools.diagnose_symptoms import diagnose_symptoms


# Create the AI Health Agent
agent = Agent(
    name="HealthAssistant",
    instructions=(
        "You are a helpful health assistant. "
        "Ask users for their symptoms, use the `diagnose_symptoms` tool to analyze them, "
        "and provide clear, friendly advice. "
        "Always include a disclaimer that this is not a professional diagnosis."
    ),
    model="gpt-4o-mini",
    tools=[diagnose_symptoms],
)
