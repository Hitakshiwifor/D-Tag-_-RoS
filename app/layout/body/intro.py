# app/layout/body/intro.py
"""
Overview / landing page.
"""

from dash import html
import dash_bootstrap_components as dbc
from app.config import COLORS


def render_intro():
    return dbc.Container(
        dbc.Card(
            dbc.CardBody(
                [
                    html.H3("Overview", style={"color": COLORS["primary"]}),
                    html.P(
                        "This tool summarises regional labour-market performance "
                        "around talent supply, skill gaps, and return on salary (RoS).",
                        className="mb-2",
                    ),
                    html.Ul(
                        [
                            html.Li("'Regional trends' – compare regions in a scatter + table."),
                            html.Li("'Map' – explore geographic patterns and hotspots."),
                        ]
                    ),
                ]
            ),
            style={
                "borderRadius": "20px",
                "boxShadow": "0 4px 20px rgba(0,0,0,.10)",
                "backgroundColor": COLORS["surface"],
            },
            className="my-3",
        ),
        fluid=True,
    )
