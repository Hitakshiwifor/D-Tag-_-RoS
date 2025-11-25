# app/layout/body/regional_trends.py
"""
Regional trends page:
- Filters & sliders at the top
- Scatter on the left
- Scrollable table on the right
"""

from dash import html, dcc, Input, Output, dash_table
import dash_bootstrap_components as dbc
import plotly.graph_objects as go
import pandas as pd

from app.config import COLORS
from app.io.queries import get_regional_trends


# ---------- Helpers -----------------------------------------------------------

def _make_scatter_figure(df: pd.DataFrame) -> go.Figure:
    """Build the supply vs RoS scatter figure."""
    if df.empty:
        fig = go.Figure()
        fig.update_layout(
            annotations=[
                dict(
                    text="No data for current filters.",
                    x=0.5,
                    y=0.5,
                    xref="paper",
                    yref="paper",
                    showarrow=False,
                    font=dict(color="#6c757d"),
                )
            ],
            xaxis=dict(visible=False),
            yaxis=dict(visible=False),
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            margin=dict(l=10, r=10, t=10, b=10),
        )
        return fig

    fig = go.Figure()
    fig.add_trace(
        go.Scatter(
            x=df["supply"],
            y=df["ros"],
            text=df["region_label"],
            mode="markers",
            marker=dict(size=10, color=COLORS["primary"], opacity=0.8),
            hovertemplate=(
                "<b>%{text}</b><br>"
                "Supply: %{x:,.0f}<br>"
                "RoS: %{y:.2%}<extra></extra>"
            ),
        )
    )
    fig.update_layout(
        xaxis_title="Supply (workers)",
        yaxis_title="Return on skills (RoS)",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        margin=dict(l=40, r=10, t=10, b=40),
        height=520,
    )
    return fig


# ---------- Layout pieces -----------------------------------------------------

def _render_filters() -> dbc.Card:
    """
    Top filter bar with Occupation + Year + sliders.

    Styled as a pill-like card slightly below the header, similar to the
    Demand Shock simulator layout.
    """
    dd_style = {"zIndex": 2000, "width": "100%"}

    # ✅ Valid options: all values are simple strings (no None)
    occupation_options = [
        {"label": "All occupations", "value": "ALL"},
        {"label": "Engineers", "value": "eng"},
        {"label": "Nurses", "value": "nurse"},
        {"label": "IT specialists", "value": "it"},
    ]

    return dbc.Card(
        dbc.CardBody(
            dbc.Row(
                [
                    # Occupation dropdown (now valid options)
                    dbc.Col(
                        [
                            dbc.Label("Occupation", className="text-muted small"),
                            dcc.Dropdown(
                                id="rt-occupation-dd",
                                options=occupation_options,
                                value="ALL",          # default: All occupations
                                clearable=False,
                                style=dd_style,
                                placeholder="Select occupation",
                            ),
                        ],
                        md=3,
                    ),

                    # Base year dropdown – made visually a bit smaller
                    dbc.Col(
                        [
                            dbc.Label("Base year", className="text-muted small"),
                            dcc.Dropdown(
                                id="rt-base-year-dd",
                                options=[
                                    {"label": "2025", "value": 2025},
                                    # later: add 2026, 2027... from DuckDB
                                ],
                                value=2025,
                                clearable=False,
                                style={**dd_style, "maxWidth": "160px"},
                            ),
                        ],
                        md=2,
                    ),

                    # GDP growth slider (negative & positive)
                    dbc.Col(
                        [
                            dbc.Label("GDP growth (vs baseline)", className="text-muted small"),
                            dcc.Slider(
                                id="rt-gdp-slider",
                                min=-3,      # -3%
                                max=5,       # +5%
                                step=0.5,
                                value=0,
                                marks={i: f"{i}%" for i in range(-3, 6)},
                            ),
                        ],
                        md=3,
                    ),

                    # Demand shock slider (negative & positive)
                    dbc.Col(
                        [
                            dbc.Label("Demand shock", className="text-muted small"),
                            dcc.Slider(
                                id="rt-demand-slider",
                                min=-0.3,    # -30%
                                max=0.3,     # +30%
                                step=0.05,
                                value=0.0,
                                marks={
                                    -0.3: "-30%",
                                    0.0: "0%",
                                    0.3: "+30%",
                                },
                            ),
                        ],
                        md=2,
                    ),

                    # Skill shock slider (0 → positive only)
                    dbc.Col(
                        [
                            dbc.Label("Skill shock (RoS uplift)", className="text-muted small"),
                            dcc.Slider(
                                id="rt-skill-slider",
                                min=0.0,    # 0% extra skill effect
                                max=0.5,    # +50% RoS uplift
                                step=0.05,
                                value=0.0,
                                marks={
                                    0.0: "0%",
                                    0.25: "+25%",
                                    0.5: "+50%",
                                },
                            ),
                        ],
                        md=2,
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




def _render_scatter_card() -> dbc.Card:
    """Left card with scatter graph."""
    return dbc.Card(
        dbc.CardBody(
            dcc.Graph(
                id="rt-scatter",
                config={"displayModeBar": False},
                style={"height": "60vh"},
            )
        ),
        style={
            "borderRadius": "20px",
            "boxShadow": "0 4px 18px rgba(0,0,0,0.10)",
        },
    )



def _render_table_card() -> dbc.Card:
    """Right card with scrollable regional table (styled like example)."""

    # Build style_data_conditional step by step to avoid syntax errors
    style_data_conditional = []

    # 1) zebra striping
    style_data_conditional.append(
        {
            "if": {"row_index": "odd"},
            "backgroundColor": "#fbfdff",
        }
    )

    # 2) hover / active / selected row effect
    style_data_conditional.append(
        {
            "if": {"state": "active"},
            "backgroundColor": "#eef4ff",
        }
    )
    style_data_conditional.append(
        {
            "if": {"state": "selected"},
            "backgroundColor": "#eef4ff",
        }
    )

    # 3) right-align numeric columns
    for col_id in ["supply", "gap", "ros"]:
        style_data_conditional.append(
            {
                "if": {"column_id": col_id},
                "textAlign": "right",
            }
        )

    # 4) left-align location column
    style_data_conditional.append(
        {
            "if": {"column_id": "region_label"},
            "textAlign": "left",
        }
    )

    table = dash_table.DataTable(
        id="rt-table",
        columns=[
            {"name": "Location", "id": "region_label"},
            {"name": "Supply (base year)", "id": "supply", "type": "numeric"},
            {"name": "Gap", "id": "gap", "type": "numeric"},
            {"name": "RoS", "id": "ros", "type": "numeric"},
        ],
        data=[],
        sort_action="native",
        style_as_list_view=True,  # cleaner “list” look

        style_table={
            "height": "60vh",
            "overflowY": "auto",
            "border": "none",
        },
        style_cell={
            "fontSize": 12,
            "padding": "10px 12px",
            "border": "none",
            "whiteSpace": "normal",
            "height": "auto",
        },
        style_header={
            "backgroundColor": "#f5f6fa",
            "fontWeight": "600",
            "borderBottom": "1px solid #dde2eb",
            "padding": "10px 12px",
        },
        style_data_conditional=style_data_conditional,
    )

    return dbc.Card(
        dbc.CardBody(table),
        style={
            "borderRadius": "20px",
            "boxShadow": "0 4px 18px rgba(0,0,0,0.10)",
        },
    )


# ---------- Public page builder ----------------------------------------------

def render_page():
    """Build full Regional trends page layout."""
    return dbc.Container(
        [
            _render_filters(),           # pill-like filter card
            dbc.Row(
                [
                    dbc.Col(_render_scatter_card(), md=5, className="mb-3"),
                    dbc.Col(_render_table_card(), md=7, className="mb-3"),
                ],
                className="g-3",
            ),
        ],
        fluid=True,
        style={
            "marginTop": "24px",         # 👈 pushes whole body below the header
            "paddingBottom": "16px",
        },
    )



# ---------- Callbacks ---------------------------------------------------------

def register_callbacks(app):
    """
    Register callbacks for Regional trends page.

    One callback:
    - Inputs: dropdowns + sliders
    - Outputs: scatter figure + table rows
    """

    @app.callback(
        Output("rt-scatter", "figure"),
        Output("rt-table", "data"),
        Input("rt-occupation-dd", "value"),
        Input("rt-base-year-dd", "value"),
        Input("rt-gdp-slider", "value"),
        Input("rt-demand-slider", "value"),
        Input("rt-skill-slider", "value"),
    )
    def _update_regional_trends(occupation, base_year, gdp, demand, skill):
        df = get_regional_trends(
            year=base_year,
            occupation=occupation,
            gdp_growth=float(gdp),
            demand_shock=float(demand),
            skill_shock=float(skill),
        )
        fig = _make_scatter_figure(df)
        return fig, df.to_dict("records")
