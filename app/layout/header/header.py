# app/layout/header/header.py
"""
Top header bar with logo + navigation tabs.
"""

from dash import html, dcc
import dash_bootstrap_components as dbc

from app.config import COLORS, APP_TITLE


NAV_ITEMS = [
    ("Overview", "bi-house-door", "/"),
    ("Regional trends", "bi-graph-up-arrow", "/regional-trends"),
    ("Map", "bi-geo-alt", "/map"),
]


def _nav_link(label: str, icon: str, href: str, pathname: str) -> dcc.Link:
    active = (href == pathname) or (href == "/" and pathname in ["/", "", "/intro", "/home"])
    cls = "nav-pill" + (" active" if active else "")

    return dcc.Link(
        html.Span(
            [
                html.I(className=f"bi {icon}", style={"marginRight": "8px"}),
                html.Span(label),
            ]
        ),
        href=href,
        className=cls,
    )


def render_header(pathname: str) -> html.Div:
    """
    Top full-width header bar:
    - logo + title on the left
    - navigation pills on the right
    """
    pathname = pathname or "/"

    nav_links = [
        _nav_link(label, icon, href, pathname)
        for (label, icon, href) in NAV_ITEMS
    ]

    return html.Div(
        dbc.Container(
            dbc.Row(
                [
                    # LEFT: logo + title
                    dbc.Col(
                        html.Div(
                            [
                                html.Img(
                                    src="/assets/SLM Dark.png",
                                    style={"height": "42px", "marginRight": "14px"},
                                ),
                                html.Span(
                                    APP_TITLE,
                                    className="fw-semibold",
                                    style={
                                        "fontSize": "24px",
                                        "color": COLORS["primary"],
                                        "whiteSpace": "nowrap",
                                    },
                                ),
                            ],
                            className="d-flex align-items-center",
                        ),
                        md="auto",
                    ),
                    # RIGHT: nav pills
                    dbc.Col(
                        html.Div(
                            nav_links,
                            className="d-flex justify-content-end align-items-center flex-wrap",
                        )
                    ),
                ],
                className="align-items-center g-2",
            ),
            fluid=True,
            style={"paddingTop": "10px", "paddingBottom": "10px"},
        ),
        style={
            "position": "sticky",
            "top": "0px",
            "zIndex": "50",
            "backgroundColor": COLORS["surface"],
            "borderBottom": "1px solid #e5e7eb",
            "boxShadow": "0 2px 4px rgba(0,0,0,0.04)",
        },
    )
