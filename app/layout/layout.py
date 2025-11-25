# app/layout/layout.py
"""
Overall page layout: header + body (router) + footer.

Routing:
    "/"               -> Overview (intro)
    "/regional-trends"-> Regional trends page
    "/map"            -> Map view page
"""

from dash import html, dcc, Input, Output
import dash_bootstrap_components as dbc

from app.layout.header.header import render_header
from app.layout.footer.footer import render_footer
from app.layout.body.intro import render_intro
from app.layout.body.regional_trends import render_page as render_rt_page
from app.layout.body.map_view import render_map_page


def serve_layout():
    """
    Return the overall Dash layout used by app.app.
    Contains:
      - Location (for URL)
      - header-slot  (filled by router)
      - page-slot    (filled by router)
      - fixed footer
    """
    return html.Div(
        [
            dcc.Location(id="url"),
            html.Div(id="header-slot"),
            html.Div(id="page-slot"),
            render_footer(),
        ]
    )


def register_layout_callbacks(app):
    """
    Register the router callback:
       URL path -> header content + page content
    """

    @app.callback(
        Output("header-slot", "children"),
        Output("page-slot", "children"),
        Input("url", "pathname"),
    )
    def _route(pathname: str):
        pathname = (pathname or "/").strip()

        # Header always rendered, with correct active tab highlighted
        header = render_header(pathname)

        # Choose page based on path
        if pathname in ("/", "/intro", "/home"):
            page = render_intro()

        elif pathname.rstrip("/") == "/regional-trends":
            page = render_rt_page()

        elif pathname.rstrip("/") == "/map":
            page = render_map_page()

        else:
            page = dbc.Container(
                html.H4(f"404 – Page not found for {pathname}", className="mt-4"),
                fluid=True,
            )

        return header, page
