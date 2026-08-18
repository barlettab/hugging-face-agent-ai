# First Agent — smolagents

My first AI Agent built with [smolagents](https://github.com/huggingface/smolagents) as part of the [Hugging Face Agents Course](https://huggingface.co/learn/agents-course).

## What it does

The agent uses multiple tools to answer questions 

- Get the current time in a specific timezone
- Search the web using DuckDuckGo
- Search Wikipedia through its API
- Generate images using a tool from the Hugging Face Hub

## Technologies

- Python
- smolagents
- Hugging Face Inference API
- Qwen/Qwen2.5-Coder-32B-Instruct
- Wikipedia REST API
- DuckDuckGo Search

## Key Concepts

This project demonstrates:

- `CodeAgent`
- `InferenceClientModel`
- Custom tools with `@tool`
- External API integration
- Loading tools from the Hugging Face Hub
- Agent tool selection and execution
EOF