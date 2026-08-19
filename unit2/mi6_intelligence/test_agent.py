from smolagents import CodeAgent, InferenceClientModel


model = InferenceClientModel(
    model_id="Qwen/Qwen2.5-Coder-32B-Instruct",
)


agent = CodeAgent(
    model=model,
    tools=[],
    additional_authorized_imports=[
        "pandas",
    ],
    max_steps=3,
)


result = agent.run("""
Create a pandas DataFrame with two cities:

London:
latitude = 51.5074
longitude = -0.1278

New York:
latitude = 40.7128
longitude = -74.0060

The DataFrame must contain:
name, latitude, longitude

Then call final_answer() with a concise description
of the DataFrame.
""")

print(result)