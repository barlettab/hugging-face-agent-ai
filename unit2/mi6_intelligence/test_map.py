import json
from pathlib import Path
from urllib.request import urlopen

import pandas as pd
import plotly.express as px


BASE_DIR = Path(__file__).resolve().parent

with open(
    BASE_DIR / "data" / "missions.json",
    encoding="utf-8",
) as f:
    data = json.load(f)


mission = data["missions"]["quantum_of_solace"]


# ============================================================
# MI6 COLORS
# ============================================================

MI6_BACKGROUND = "#050A0F"
MI6_LAND = "#050A0F"
MI6_BORDER = "#007A5E"
MI6_BORDER_SUBTLE = "#263C35"

MI6_CYAN = "#00D4FF"

MI6_PANEL = "#07131A"
MI6_TEXT = "#E6F1FF"


# ============================================================
# WORLD GEOJSON
# ============================================================

WORLD_GEOJSON_URL = (
    "https://raw.githubusercontent.com/"
    "datasets/geo-countries/master/data/countries.geojson"
)


print()
print("Loading world boundaries...")


with urlopen(WORLD_GEOJSON_URL) as response:
    world_geojson = json.load(response)


print("World boundaries loaded.")


# ============================================================
# VEHICLE LOOKUP
# ============================================================

vehicle_lookup = {
    vehicle["name"]: vehicle
    for vehicle in mission.get("vehicles", [])
}


# ============================================================
# LOCATION DATA
# ============================================================

rows = []


for location in mission["locations"]:

    vehicle_names = location.get(
        "vehicles",
        [],
    )

    vehicle_lines = []

    total_value = 0

    for vehicle_name in vehicle_names:

        vehicle = vehicle_lookup.get(
            vehicle_name
        )

        if not vehicle:
            continue

        value = vehicle.get(
            "estimated_value_usd",
            0,
        )

        if isinstance(value, (int, float)):
            total_value += value

        vehicle_lines.append(
            f"• {vehicle_name} — "
            f"${value:,.0f}"
        )

    if vehicle_lines:
        vehicles_html = "<br>".join(
            vehicle_lines
        )
    else:
        vehicles_html = "No vehicles recorded"

    rows.append(
        {
            "location": location["name"],
            "latitude": location["latitude"],
            "longitude": location["longitude"],
            "role": location["role"],
            "vehicles": vehicles_html,
            "total_value": total_value,
        }
    )


df = pd.DataFrame(rows)


# ============================================================
# MAP
# ============================================================

fig = px.scatter_map(
    df,
    lat="latitude",
    lon="longitude",
    zoom=1,
    height=700,
)


# ============================================================
# COUNTRY FILL + BORDERS
# ============================================================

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

                # ------------------------------------------------
                # WORLD / COUNTRY FILL
                # ------------------------------------------------

                {
                    "id": "country-fill",

                    "type": "fill",

                    "source": "world",

                    "paint": {
                        "fill-color": MI6_LAND,
                        "fill-opacity": 1,
                    },

                },

                # ------------------------------------------------
                # COUNTRY BORDERS
                # ------------------------------------------------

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
    }
)


# ============================================================
# MI6 MARKERS
# ============================================================

fig.update_traces(
    marker={
        "size": 12,
        "color": MI6_CYAN,
    },

    customdata=df[
        [
            "location",
            "role",
            "vehicles",
            "total_value",
        ]
    ].values,

    hovertemplate=(
        "<b>MI6 // FIELD INTELLIGENCE</b>"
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


# ============================================================
# MI6 VISUAL STYLE
# ============================================================

fig.update_layout(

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
            "MI6 // "
            f"{mission['title'].upper()}"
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


# ============================================================
# SAVE
# ============================================================

output = BASE_DIR / "test_map.html"

fig.write_html(
    output,
    include_plotlyjs=True,
)


# ============================================================
# RESULT
# ============================================================

print()
print("MI6 MAP GENERATED")
print("-" * 40)
print(
    f"Mission: {mission['title']}"
)
print(
    f"Locations: {len(rows)}"
)
print(
    f"File: {output}"
)
print()