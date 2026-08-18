from smolagents import (
    CodeAgent,
    DuckDuckGoSearchTool,
    InferenceClientModel,
    load_tool,
    tool,
)

from urllib.parse import quote
import datetime
import requests
import pytz
import yaml

@tool
def search_wikipedia(topic: str) -> str:
    """Searches Wikipedia and returns a summary about a topic.

    Args:
        topic: The topic to search for.
    """
    encoded_topic = quote(topic.replace(" ", "_"))

    url = f"https://en.wikipedia.org/api/rest_v1/page/summary/{encoded_topic}"

    headers = {
    "User-Agent": "HuggingFaceAgentsCourse/1.0"
    }

    response = requests.get(url, headers=headers)

    if response.status_code != 200:
        return f"Could not find information about {topic}."

    data = response.json()

    return data.get(
        "extract",
        f"No summary found for {topic}."
    )


@tool
def get_current_time_in_timezone(timezone: str) -> str:
    """A tool that fetches the current local time in a specified timezone.

    Args:
        timezone: A string representing a valid timezone
        (e.g., 'America/New_York').
    """
    try:
        tz = pytz.timezone(timezone)

        local_time = datetime.datetime.now(tz).strftime(
            "%Y-%m-%d %H:%M:%S"
        )

        return f"The current local time in {timezone} is: {local_time}"

    except Exception as e:
        return f"Error fetching time for timezone '{timezone}': {str(e)}"


model = InferenceClientModel(
    max_tokens=2096,
    temperature=0.5,
    model_id="Qwen/Qwen2.5-Coder-32B-Instruct",
)

image_generation_tool = load_tool(
    "agents-course/text-to-image",
    trust_remote_code=True,
)

agent = CodeAgent(
    model=model,
    tools=[
        get_current_time_in_timezone,
        DuckDuckGoSearchTool(),
        image_generation_tool,
        search_wikipedia

    ],
    max_steps=6,
    verbosity_level=1,
)

response = agent.run(
    """
    Tell me about São Paulo, Brazil.

    First, find the current local time in São Paulo.
    Then, use Wikipedia to give me a brief historical overview of the city.
    Use web search to find one interesting current fact about São Paulo.
    Finally, generate an image representing São Paulo.

    Combine the results into a concise response and clearly identify
    the information obtained from each tool.
    """
)

print(response)