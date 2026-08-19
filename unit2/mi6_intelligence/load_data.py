import json
from pathlib import Path


DATABASE_PATH = (
    Path(__file__).resolve().parent
    / "data"
    / "missions.json"
)


def load_data():
    """
    Loads the MI6 mission database from the JSON file.
    """

    if not DATABASE_PATH.exists():
        raise FileNotFoundError(
            f"Mission database not found: {DATABASE_PATH}"
        )

    with DATABASE_PATH.open(
        "r",
        encoding="utf-8",
    ) as file:
        data = json.load(file)

    if not isinstance(data, dict):
        raise ValueError(
            "missions.json must contain a JSON object."
        )

    if "missions" not in data:
        raise ValueError(
            "missions.json must contain a 'missions' object."
        )

    return data