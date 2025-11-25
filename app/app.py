# app/app.py
"""
Main entry for Dash application (3 pages: Overview, Regional trends, Map).
"""

from dash import Dash
import dash_bootstrap_components as dbc

from app.config import APP_TITLE, THEME, PORT
from app.layout.layout import serve_layout, register_layout_callbacks
from app.layout.body.regional_trends import register_callbacks as register_rt_callbacks
from app.layout.body.map_view import register_map_callbacks


# --- Create Dash app ---------------------------------------------------------
app = Dash(
    __name__,
    external_stylesheets=[THEME],
    suppress_callback_exceptions=True,
    title=APP_TITLE,
)
server = app.server

# custom HTML template (for Bootstrap Icons)
app.index_string = """
<!DOCTYPE html>
<html>
<head>
  {%metas%}
  <title>{%title%}</title>
  {%favicon%}
  <link rel="stylesheet"
        href="https://cdn.jsdelivr.net/npm/bootstrap-icons@1.11.3/font/bootstrap-icons.css">
  {%css%}
</head>
<body>
  {%app_entry%}
  <footer>
    {%config%}
    {%scripts%}
    {%renderer%}
  </footer>
</body>
</html>
"""

# --- Layout + router + per-page callbacks ------------------------------------
app.layout = serve_layout()
register_layout_callbacks(app)
register_rt_callbacks(app)
register_map_callbacks(app)

if __name__ == "__main__":
    app.run(debug=True, port=PORT)
