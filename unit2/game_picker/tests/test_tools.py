from tools import (
    search_games,
    get_game_details,
)


def test_search_games_by_genre():
    result = search_games("Adventure")

    assert "The Legend of Zelda: Breath of the Wild" in result
    assert "The Legend of Zelda: Link's Awakening" in result
    assert "Super Mario Odyssey" in result


def test_search_games_by_vibe():
    result = search_games("cozy")

    assert "The Legend of Zelda: Link's Awakening" in result
    assert "Animal Crossing: New Horizons" in result
    assert "Kirby and the Forgotten Land" in result


def test_search_games_by_platform():
    result = search_games("Nintendo Switch")

    assert "The Legend of Zelda: Breath of the Wild" in result
    assert "Super Mario Odyssey" in result


def test_search_games_no_match():
    result = search_games("Football")

    assert "No games found" in result

def test_get_game_details_without_api_key(monkeypatch):
    monkeypatch.delenv("RAWG_API_KEY", raising=False)

    result = get_game_details("The Legend of Zelda")

    assert "RAWG API key is not configured" in result