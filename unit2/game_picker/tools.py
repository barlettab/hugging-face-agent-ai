import json
import os
from pathlib import Path

import requests
from dotenv import load_dotenv
from smolagents import tool


load_dotenv()


@tool
def search_games(preference: str) -> str:
    """
    Searches the local Nintendo game catalog for games
    related to a user's preference.

    The search considers:
    - title
    - platform
    - genres
    - difficulty
    - vibe

    Args:
        preference: A game genre, style, platform, or vibe
        expressed by the user.
    """

    games_path = Path("data/games.json")

    games = json.loads(
        games_path.read_text(encoding="utf-8")
    )

    preference_lower = preference.lower()

    results = []

    for game in games:
        searchable_text = " ".join(
            [
                game["title"],
                game["platform"],
                *game["genres"],
                game["difficulty"],
                *game["vibe"],
            ]
        ).lower()

        if preference_lower in searchable_text:
            results.append(game)

    if not results:
        return "No games found matching the preference."

    return json.dumps(
        results,
        indent=2,
        ensure_ascii=False,
    )


@tool
def get_game_details(title: str) -> str:
    """
    Searches the RAWG Video Games Database API for detailed
    information about a game.

    Returns information such as:
    - title
    - release date
    - description
    - rating
    - Metacritic score
    - average playtime
    - genres
    - platforms

    Args:
        title: The title of the game to search for.
    """

    api_key = os.getenv("RAWG_API_KEY")

    if not api_key:
        return (
            "RAWG API key is not configured. "
            "Set RAWG_API_KEY in the .env file."
        )

    response = requests.get(
        "https://api.rawg.io/api/games",
        params={
            "key": api_key,
            "search": title,
            "page_size": 5,
        },
        timeout=10,
    )

    response.raise_for_status()

    data = response.json()

    results = data.get("results", [])

    if not results:
        return f"No game found matching '{title}'."

    game = results[0]

    return json.dumps(
        {
            "id": game.get("id"),
            "title": game.get("name"),
            "release_date": game.get("released"),
            "rating": game.get("rating"),
            "metacritic": game.get("metacritic"),
            "playtime_hours": game.get("playtime"),
            "genres": [
                genre["name"]
                for genre in game.get("genres", [])
            ],
            "platforms": [
                platform["platform"]["name"]
                for platform in game.get("platforms", [])
            ],
        },
        indent=2,
        ensure_ascii=False,
    )