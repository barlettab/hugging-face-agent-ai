# 🎮 Nintendo Game Picker

An AI-powered Nintendo game recommendation agent built with **Python** and **smolagents** as part of Unit 2 of the Hugging Face Agents Course.

The agent can search for Nintendo games and retrieve detailed information about selected titles using an external game API.

## ✨ What it does

The agent can:

* Search for Nintendo games
* Retrieve detailed information about a specific game
* Use custom tools to interact with an external API
* Handle missing API credentials and API errors
* Combine tools to answer user requests

## 🏗️ How it works

The project uses a `CodeAgent` from `smolagents` to decide which tool to use based on the user's request.

```text
User
  ↓
CodeAgent
  ↓
Custom Tools
  ├── Search games
  └── Get game details
        ↓
   External Game API
        ↓
     Response
```

The agent handles the reasoning, while the tools handle communication with the external API.

## 🧰 Tech Stack

* Python
* smolagents
* Requests
* External API
* pytest
* Git / GitHub

## 📁 Project Structure

```text
game_picker/
├── app.py
├── tools.py
├── data/
├── tests/
├── requirements.txt
└── README.md
```

### `app.py`

Creates and runs the `CodeAgent`.

### `tools.py`

Contains the custom tools used by the agent to interact with the game API.

### `data/`

Contains project data used by the application.

### `tests/`

Contains automated tests for the project's tools and error handling.

## 🧪 Testing

Run the test suite with:

```bash
pytest -q
```

The tests cover the main tool behavior, including API-related error cases.

## 🔑 API Configuration

The project requires an API key to access game data.

Configure the required API credentials in your environment before running the agent.

> Never commit API keys or other secrets to GitHub.

## 📚 Course Context

This project was developed during **Unit 2 — Building Agents** of the [Hugging Face Agents Course](https://huggingface.co/learn/agents-course/).

It applies the concepts introduced throughout the unit to a practical use case involving an AI agent, custom tools, an external API, and automated testing.

## 🚀 What I practiced

* Building agents with `smolagents`
* Designing custom tools
* Integrating external APIs
* Handling API failures and missing credentials
* Writing automated tests with `pytest`
* Separating agent logic from tool logic
* Structuring a small Python AI project

This project is part of my ongoing practice building AI agents with Python.
