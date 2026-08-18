from smolagents import CodeAgent, InferenceClientModel, tool


@tool
def suggest_menu(occasion: str) -> str:
    """
    Suggest a menu based on the occasion.

    Args:
        occasion: The type of occasion.
    """
    if occasion == "casual":
        return "Pizza, snacks, and drinks."
    elif occasion == "formal":
        return "3-course dinner with wine and dessert."
    elif occasion == "superhero":
        return "Buffet with high-energy and healthy food."
    else:
        return "Custom menu for the butler."


agent = CodeAgent(
    tools=[suggest_menu],
    model=InferenceClientModel(),
)

agent.run("Prepare a formal menu for the party.")