# app/layout/body/map_view.py
"""
Map view page (components only for now).

Filters:
    - Year
    - Sex
    - Age group
    - Location (Region)
    - Metric (Supply / Gap / RoS)

Main area:
    - Card with a map placeholder (dcc.Graph).
"""

from dash import html, dcc, Input, Output
import dash_bootstrap_components as dbc
import plotly.graph_objects as go

from app.config import COLORS


# ---------- Helper: placeholder figure --------------------------------------

def _make_empty_map_figure(metric_label: str) -> go.Figure:
    fig = go.Figure()
    fig.update_layout(
        title=f"Map placeholder – {metric_label}",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        margin=dict(l=10, r=10, t=40, b=10),
        annotations=[
            dict(
                text="Map will appear here once data & shapes are connected.",
                x=0.5,
                y=0.5,
                xref="paper",
                yref="paper",
                showarrow=False,
                font=dict(color="#6c757d", size=14),
            )
        ],
        xaxis=dict(visible=False),
        yaxis=dict(visible=False),
    )
    return fig


# ---------- Layout pieces: filters + map card -------------------------------

def _render_map_filters() -> dbc.Card:
    dd_style = {"zIndex": 2000, "width": "100%"}

    year_options = [
        {"label": "2023", "value": 2023},
        {"label": "2024", "value": 2024},
        {"label": "2025", "value": 2025},
    ]

    sex_options = [
        {"label": "All", "value": "ALL"},
        {"label": "Female", "value": "F"},
        {"label": "Male", "value": "M"},
    ]

    age_options = [
        {"label": "All ages", "value": "ALL"},
        {"label": "15–24", "value": "15_24"},
        {"label": "25–54", "value": "25_54"},
        {"label": "55–64", "value": "55_64"},
    ]

    region_options = [
        {"label": "All regions", "value": "ALL"},
        {"label": "Stuttgart (DE11)", "value": "DE11"},
        {"label": "Kraków (PL12)", "value": "PL12"},
        {"label": "Île-de-France (FR10)", "value": "FR10"},
    ]

    metric_options = [
        {"label": "Supply", "value": "supply"},
        {"label": "Gap", "value": "gap"},
        {"label": "Return on salary (RoS)", "value": "ros"},
    ]

    return dbc.Card(
        dbc.CardBody(
            dbc.Row(
                [
                    dbc.Col(
                        [
                            dbc.Label("Year", className="text-muted small"),
                            dcc.Dropdown(
                                id="map-year-dd",
                                options=year_options,
                                value=2025,
                                clearable=False,
                                style=dd_style,
                            ),
                        ],
                        md=2,
                    ),
                    dbc.Col(
                        [
                            dbc.Label("Sex", className="text-muted small"),
                            dcc.Dropdown(
                                id="map-sex-dd",
                                options=sex_options,
                                value="ALL",
                                clearable=False,
                                style=dd_style,
                            ),
                        ],
                        md=2,
                    ),
                    dbc.Col(
                        [
                            dbc.Label("Age group", className="text-muted small"),
                            dcc.Dropdown(
                                id="map-age-dd",
                                options=age_options,
                                value="ALL",
                                clearable=False,
                                style=dd_style,
                            ),
                        ],
                        md=2,
                    ),
                    dbc.Col(
                        [
                            dbc.Label("Location (region)", className="text-muted small"),
                            dcc.Dropdown(
                                id="map-region-dd",
                                options=region_options,
                                value="ALL",
                                clearable=False,
                                style=dd_style,
                            ),
                        ],
                        md=3,
                    ),
                    dbc.Col(
                        [
                            dbc.Label("Metric", className="text-muted small"),
                            dcc.Dropdown(
                                id="map-metric-dd",
                                options=metric_options,
                                value="supply",
                                clearable=False,
                                style=dd_style,
                            ),
                        ],
                        md=3,
                    ),
                ],
                className="g-3 align-items-end",
            )
        ),
        style={
            "borderRadius": "18px",
            "boxShadow": "0 2px 10px rgba(0,0,0,.06)",
            "backgroundColor": COLORS["surface"],
            "marginLeft": "4px",
            "marginRight": "4px",
        },
        className="mb-3",
    )


def _render_map_card() -> dbc.Card:
    return dbc.Card(
        dbc.CardBody(
            dcc.Graph(
                id="map-choropleth",
                config={"displayModeBar": False},
                style={"height": "70vh"},
            )
        ),
        style={
            "borderRadius": "20px",
            "boxShadow": "0 4px 18px rgba(0,0,0,0.10)",
        },
    )


def render_map_page():
    """Build full Map view page layout (components only)."""
    return dbc.Container(
        [
            _render_map_filters(),
            _render_map_card(),
        ],
        fluid=True,
        style={
            "marginTop": "24px",
            "paddingBottom": "16px",
        },
    )


# ---------- Callbacks --------------------------------------------------------

def register_map_callbacks(app):
    """
    Simple placeholder callback for the map view.

    Right now this just returns a placeholder figure and ignores the filters.
    """
    @app.callback(
        Output("map-choropleth", "figure"),
        Input("map-year-dd", "value"),
        Input("map-sex-dd", "value"),
        Input("map-age-dd", "value"),
        Input("map-region-dd", "value"),
        Input("map-metric-dd", "value"),
    )
    def _update_map(year, sex, age, region, metric):
        metric_label = {
            "supply": "Supply",
            "gap": "Gap",
            "ros": "Return on salary (RoS)",
        }.get(metric, "Metric")

        return _make_empty_map_figure(metric_label)
