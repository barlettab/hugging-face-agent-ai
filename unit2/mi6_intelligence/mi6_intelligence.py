import json
from pathlib import Path
from urllib.request import urlopen

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from smolagents import CodeAgent, InferenceClientModel

from load_data import load_data


BASE_DIR = Path(__file__).resolve().parent

MAP_HTML_PATH = BASE_DIR / "saved_map.html"
MAP_PNG_PATH = BASE_DIR / "saved_map.png"


# =============================================================
# MI6 VISUAL CONFIGURATION
# =============================================================

MI6_BACKGROUND = "#050A0F"
MI6_LAND = "#050A0F"
MI6_BORDER = "#007A5E"

MI6_PANEL = "#07131A"
MI6_CYAN = "#00D4FF"

MI6_TEXT = "#E6F1FF"
MI6_MUTED = "#8FA6A0"
MI6_GOLD = "#C8A951"


# =============================================================
# MODEL
# =============================================================

def create_model():
    """
    Creates the Qwen coding model through Hugging Face.
    """

    return InferenceClientModel(
        model_id="Qwen/Qwen2.5-Coder-32B-Instruct",
    )


# =============================================================
# LOCATION AGENT
# =============================================================

def create_location_agent(model):
    """
    Creates the specialized agent responsible for
    analyzing mission locations.
    """

    return CodeAgent(
        model=model,
        tools=[],
        name="location_agent",
        description=(
            "MI6 geographic intelligence specialist. "
            "Analyze mission locations and associated vehicles "
            "supplied by the manager. "
            "Use only the coordinates and intelligence provided "
            "in the mission database."
        ),
        additional_authorized_imports=[
            "pandas",
            "plotly",
            "plotly.express",
            "plotly.graph_objects",
        ],
        max_steps=5,
    )


# =============================================================
# VEHICLE AGENT
# =============================================================

def create_vehicle_agent(model):
    """
    Creates the specialized agent responsible for
    analyzing mission vehicles.
    """

    return CodeAgent(
        model=model,
        tools=[],
        name="vehicle_agent",
        description=(
            "MI6 vehicle intelligence specialist. "
            "Analyze the vehicles supplied by the manager. "
            "Identify their names, types, operational roles "
            "and estimated values. "
            "Use only the supplied information. "
            "Do not search the internet or invent data."
        ),
        max_steps=3,
    )


# =============================================================
# MANAGER AGENT
# =============================================================

def create_manager_agent(
    model,
    location_agent,
    vehicle_agent,
):
    """
    Creates the manager agent responsible for coordinating
    the specialized MI6 intelligence agents.
    """

    return CodeAgent(
        model=model,
        tools=[],
        managed_agents=[
            location_agent,
            vehicle_agent,
        ],
        max_steps=6,
    )


# =============================================================
# DATA PREPARATION
# =============================================================

def prepare_vehicle_lookup(vehicles):
    """
    Creates a dictionary allowing fast vehicle lookup by name.
    """

    return {
        vehicle["name"]: vehicle
        for vehicle in vehicles
        if isinstance(vehicle, dict) and "name" in vehicle
    }


def format_currency(value):
    """
    Formats a USD value for the MI6 interface.
    """

    if value is None:
        return "N/A"

    return f"${value:,.0f}"


def build_location_dataframe(locations, vehicles):
    """
    Combines location data with associated vehicle intelligence.
    """

    vehicle_lookup = prepare_vehicle_lookup(vehicles)

    rows = []

    for location in locations:
        location_vehicles = []

        total_value = 0

        for vehicle_name in location.get("vehicles", []):
            vehicle = vehicle_lookup.get(vehicle_name)

            if not vehicle:
                continue

            value = vehicle.get("estimated_value_usd")

            if isinstance(value, (int, float)):
                total_value += value

            location_vehicles.append(
                {
                    "name": vehicle.get("name", "Unknown"),
                    "type": vehicle.get("type", "Unknown"),
                    "value": value,
                }
            )

        rows.append(
            {
                "location": location["name"],
                "latitude": location["latitude"],
                "longitude": location["longitude"],
                "role": location.get("role", ""),
                "vehicles": location_vehicles,
                "total_vehicle_value": total_value,
            }
        )

    return pd.DataFrame(rows)
# =============================================================
# MI6 MAP
# =============================================================

def create_mi6_map(
    locations,
    vehicles,
    mission_title,
):
    """
    Creates the interactive MI6 geographic intelligence map.

    Visual design:
    - Black world map
    - Green country borders
    - Cyan mission markers
    - Custom MI6 hover intelligence panel
    """

    df = build_location_dataframe(
        locations,
        vehicles,
    )

    if df.empty:
        raise ValueError(
            "No mission locations were supplied."
        )

    # ---------------------------------------------------------
    # WORLD GEOJSON
    # ---------------------------------------------------------

    world_geojson_url = (
        "https://raw.githubusercontent.com/"
        "datasets/geo-countries/master/data/countries.geojson"
    )

    with urlopen(world_geojson_url) as response:
        world_geojson = json.load(response)

    # ---------------------------------------------------------
    # PREPARE VEHICLE HTML
    # ---------------------------------------------------------

    vehicle_html = []

    for vehicles_at_location in df["vehicles"]:

        if not vehicles_at_location:
            vehicle_html.append(
                "No vehicles recorded"
            )
            continue

        lines = []

        for vehicle in vehicles_at_location:

            vehicle_name = vehicle["name"]
            vehicle_value = vehicle["value"]

            if vehicle_value is None:
                lines.append(
                    f"• {vehicle_name} — N/A"
                )
            else:
                lines.append(
                    f"• {vehicle_name} — "
                    f"${vehicle_value:,.0f}"
                )

        vehicle_html.append(
            "<br>".join(lines)
        )

    df["vehicles_html"] = vehicle_html

    # ---------------------------------------------------------
    # BASE MAP
    # ---------------------------------------------------------

    fig = px.scatter_map(
        df,
        lat="latitude",
        lon="longitude",
        zoom=1,
        height=700,
    )

    # ---------------------------------------------------------
    # CUSTOM MI6 HOVER
    # ---------------------------------------------------------

    fig.update_traces(
        marker={
            "size": 12,
            "color": MI6_CYAN,
        },

        customdata=df[
            [
                "location",
                "role",
                "vehicles_html",
                "total_vehicle_value",
            ]
        ].values,

        hovertemplate=(
            "<b>MI6 --  FIELD INTELLIGENCE</b>"
            "<br><br>"

            "<b>%{customdata[0]}</b>"
            "<br>"
            "────────────────────────"
            "<br><br>"

            "%{customdata[1]}"
            "<br><br>"

            "<b>ASSETS</b>"
            "<br>"
            "%{customdata[2]}"
            "<br><br>"

            "<b>ESTIMATED ASSET VALUE</b>"
            "<br>"
            "$%{customdata[3]:,.0f}"

            "<extra></extra>"
        ),
    )

    # ---------------------------------------------------------
    # BLACK MAP + GREEN BORDERS
    # ---------------------------------------------------------

    fig.update_layout(
        map={
            "style": {
                "version": 8,

                "sources": {
                    "world": {
                        "type": "geojson",
                        "data": world_geojson,
                    }
                },

                "layers": [

                    # -----------------------------------------
                    # COUNTRY FILL
                    # -----------------------------------------

                    {
                        "id": "country-fill",
                        "type": "fill",
                        "source": "world",
                        "paint": {
                            "fill-color": MI6_LAND,
                            "fill-opacity": 1,
                        },
                    },

                    # -----------------------------------------
                    # COUNTRY BORDERS
                    # -----------------------------------------

                    {
                        "id": "country-borders",
                        "type": "line",
                        "source": "world",
                        "paint": {
                            "line-color": MI6_BORDER,
                            "line-width": 0.8,
                            "line-opacity": 0.75,
                        },
                    },

                ],
            },

            "center": {
                "lat": 20,
                "lon": 0,
            },

            "zoom": 1,
        },

        paper_bgcolor=MI6_BACKGROUND,

        plot_bgcolor=MI6_BACKGROUND,

        font={
            "color": MI6_TEXT,
            "family": "Arial",
        },

        hoverlabel={
            "bgcolor": MI6_PANEL,
            "bordercolor": MI6_CYAN,
            "font": {
                "color": MI6_TEXT,
                "family": "Arial",
                "size": 13,
            },
            "align": "left",
        },

        title={
            "text": (
                f"MI6 // {mission_title.upper()}"
            ),
            "font": {
                "size": 22,
                "color": MI6_CYAN,
            },
        },

        margin={
            "l": 0,
            "r": 0,
            "t": 65,
            "b": 0,
        },
    )

    return fig

# =============================================================
# MAIN MISSION RESEARCH
# =============================================================

def research_mission(mission_id):
    """
    Coordinates the MI6 intelligence agents for one mission.
    """

    data = load_data()

    missions = data.get("missions")

    if not isinstance(missions, dict):
        raise ValueError(
            "missions.json must contain a 'missions' object."
        )

    mission = missions.get(mission_id)

    if not mission:
        raise ValueError(
            f"Mission '{mission_id}' was not found."
        )

    title = mission["title"]

    locations = mission.get(
        "locations",
        [],
    )

    vehicles = mission.get(
        "vehicles",
        [],
    )

    print()
    print("=" * 60)
    print("MI6 CLASSIFIED INTELLIGENCE")
    print("=" * 60)
    print(f"Mission: {title}")
    print()

    # =========================================================
    # MODEL
    # =========================================================

    model = create_model()

    # =========================================================
    # SPECIALIZED AGENTS
    # =========================================================

    location_agent = create_location_agent(
        model
    )

    vehicle_agent = create_vehicle_agent(
        model
    )

    # =========================================================
    # MANAGER AGENT
    # =========================================================

    manager_agent = create_manager_agent(
        model,
        location_agent,
        vehicle_agent,
    )

    # =========================================================
    # CREATE MAP DIRECTLY IN PYTHON
    # =========================================================

    print(
        "[1/3] Preparing MI6 geographic intelligence..."
    )

    fig = create_mi6_map(
        locations=locations,
        vehicles=vehicles,
        mission_title=title,
    )

    print(
        "[2/3] Saving interactive intelligence map..."
    )

    fig.write_html(
        str(MAP_HTML_PATH),
        include_plotlyjs=True,
    )

    print(
        f"Interactive map saved: {MAP_HTML_PATH}"
    )

    # =========================================================
    # STATIC PNG
    # =========================================================

    print(
        "[3/3] Attempting static map generation..."
    )

    try:
        fig.write_image(
            str(MAP_PNG_PATH)
        )

        print(
            f"Static map saved: {MAP_PNG_PATH}"
        )

    except Exception as exc:
        print(
            "Static PNG could not be generated."
        )
        print(
            f"Reason: {exc}"
        )
        print(
            "The interactive HTML map is still available."
        )

    print()

    # =========================================================
    # AGENT TASK
    # =========================================================

    task = f"""
MI6 CLASSIFIED MISSION

Mission: {title}

You are the MI6 intelligence manager.

Coordinate two specialized agents:

1. location_agent
2. vehicle_agent

The mission database already contains all required
intelligence.

Do NOT search the internet.
Do NOT use external APIs.
Do NOT invent information.

============================================================
MISSION LOCATIONS
============================================================

{json.dumps(
    locations,
    indent=2,
    ensure_ascii=False,
)}

============================================================
MISSION VEHICLES
============================================================

{json.dumps(
    vehicles,
    indent=2,
    ensure_ascii=False,
)}

============================================================
LOCATION AGENT
============================================================

Delegate the geographic intelligence analysis to
location_agent.

The interactive map has already been generated directly
by the Python application.

The location agent must NOT generate another map.

Instead, analyze:

- all supplied locations;
- their operational roles;
- the vehicles associated with each location.

Use only the supplied information.

============================================================
VEHICLE AGENT
============================================================

Delegate the vehicle analysis to vehicle_agent.

The vehicle agent must:

- analyze all supplied vehicles;
- report their names;
- report their types;
- report their operational roles;
- report their estimated values;
- calculate the total estimated mission vehicle value;
- use only the supplied information;
- never search the internet;
- never invent data.

============================================================
FINAL REPORT
============================================================

After both agents complete their analysis, produce a concise
MI6 intelligence report containing:

MISSION

LOCATION INTELLIGENCE

VEHICLE INTELLIGENCE

MAP

Include:

- mission title;
- number of locations;
- number of vehicles;
- total estimated vehicle value;
- confirmation that the interactive map exists.

The interactive map has been saved as:

saved_map.html

A static PNG may also exist as:

saved_map.png

Do not discuss:

- actors
- filming
- production
- studios
- casting

Focus exclusively on Agent 007's fictional
in-universe mission.

When everything is complete, call final_answer().
"""

    print(
        "MI6 manager coordinating intelligence agents..."
    )
    print()

    result = manager_agent.run(
        task
    )

    print(
        "MI6 FINAL INTELLIGENCE"
    )
    print(
        "-" * 60
    )

    print(result)

    print()

    print(
        "=" * 60
    )

    print(
        "MISSION INTELLIGENCE COMPLETE"
    )

    print(
        "=" * 60
    )

    print()

    if MAP_HTML_PATH.exists():
        print(
            f"Interactive map: {MAP_HTML_PATH}"
        )

    if MAP_PNG_PATH.exists():
        print(
            f"Static map:       {MAP_PNG_PATH}"
        )
    else:
        print(
            "Static map:       Not generated"
        )

    print()


# =============================================================
# ENTRY POINT
# =============================================================

def main():
    research_mission(
        "quantum_of_solace"
    )


if __name__ == "__main__":
    main()