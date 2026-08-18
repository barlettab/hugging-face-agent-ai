from smolagents import Tool, tool


@tool
def suggest_menu(occasion: str) -> str:
    """
    Suggests a menu based on the occasion.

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


@tool
def catering_service_tool(query: str) -> str:
    """
    Returns the highest-rated catering service in Gotham City.

    Args:
        query: A search term for finding catering services.
    """
    services = {
        "Gotham Catering Co.": 4.9,
        "Wayne Manor Catering": 4.8,
        "Gotham City Events": 4.7,
    }

    return max(services, key=services.get)


class SuperheroPartyThemeTool(Tool):
    name = "superhero_party_theme_generator"

    description = """
    Suggests creative superhero-themed party ideas based on a category.
    """

    inputs = {
        "category": {
            "type": "string",
            "description": (
                "The type of superhero party, such as "
                "'classic heroes', 'villain masquerade', "
                "or 'futuristic Gotham'."
            ),
        }
    }

    output_type = "string"

    def forward(self, category: str):
        themes = {
            "classic heroes": (
                "Justice League Gala: Guests come dressed as "
                "their favorite DC heroes."
            ),
            "villain masquerade": (
                "Gotham Rogues' Ball: A mysterious masquerade "
                "inspired by classic Batman villains."
            ),
            "futuristic gotham": (
                "Neo-Gotham Night: A cyberpunk-style party "
                "inspired by Batman Beyond."
            ),
        }

        return themes.get(
            category.lower(),
            "Theme not found."
        )