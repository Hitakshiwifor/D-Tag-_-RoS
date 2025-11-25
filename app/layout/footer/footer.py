# app/layout/footer/footer.py
"""
Simple footer at bottom of the page.
"""

from dash import html
import dash_bootstrap_components as dbc
from app.config import COLORS


def render_footer():
    return dbc.Container(
        html.Div(
            "© 2025 – Regional Talent Dashboard",
            style={
                "padding": "8px 0",
                "fontSize": "12px",
                "color": COLORS["gray_header"],
                "textAlign": "center",
            },
        ),
        fluid=True,
        className="mt-2 mb-2",
    )
