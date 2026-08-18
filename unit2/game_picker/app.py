from smolagents import CodeAgent, InferenceClientModel

from tools import search_games


agent = CodeAgent(
    tools=[search_games],
    model=InferenceClientModel(
        model_id="Qwen/Qwen2.5-Coder-32B-Instruct"
    ),
    max_steps=3,
)


user_preference = input(
    "What kind of Nintendo game are you looking for? "
)


agent.run(
    f"""
    You are a Nintendo game recommendation assistant.

    The user's preference is:

    {user_preference}

    Use the search_games tool to find relevant games
    from the local catalog.

    Recommend the most relevant games found.

    Do not invent games that are not returned by the tool.

    Explain briefly why each recommended game matches
    the user's preference.
    """
)