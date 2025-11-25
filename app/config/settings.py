# app/config/settings.py
"""
Generic app settings (title, theme, port).
"""

import os
import dash_bootstrap_components as dbc

APP_TITLE = "Regional Talent Dashboard"
THEME = dbc.themes.FLATLY
PORT = int(os.environ.get("PORT", "8050"))
