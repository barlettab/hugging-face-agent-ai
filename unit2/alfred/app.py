from smolagents import (
    CodeAgent,
    DuckDuckGoSearchTool,
    FinalAnswerTool,
    InferenceClientModel,
    VisitWebpageTool,
)

from tools import suggest_menu, catering_service_tool, SuperheroPartyThemeTool


agent = CodeAgent(
    tools=[
        DuckDuckGoSearchTool(),
        VisitWebpageTool(),
        suggest_menu,
        catering_service_tool,
        SuperheroPartyThemeTool(),
        FinalAnswerTool(),
    ],
    model=InferenceClientModel(
        model_id="Qwen/Qwen2.5-Coder-32B-Instruct"
    ),
    max_steps=10,
    verbosity_level=2,
)

if __name__ == "__main__":
    agent.run(
        "Give me the best playlist for a party at Wayne's mansion. "
        "The party idea is a 'villain masquerade' theme."
    )