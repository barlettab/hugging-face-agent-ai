# Alfred — Party Preparator Agent

A small AI agent built with `smolagents` as part of Unit 2 of the Hugging Face Agents Course.

Alfred is a party preparation assistant for Wayne Manor. He can search the web, suggest menus, find catering services, generate party themes, and use Python code to solve tasks.

## What it demonstrates

- `CodeAgent` with Hugging Face models
- Built-in tools such as web search and webpage browsing
- Custom tools with `@tool`
- Custom tools using the `Tool` class
- Python imports and code execution
- Multi-tool agent workflows
- Agent observability with OpenTelemetry and Langfuse

## Examples

### Playlist

Uses `DuckDuckGoSearchTool` to search for music recommendations.

```bash
python playlist.py