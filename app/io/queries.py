# app/io/queries.py
"""
Dummy data layer for now.

Later: replace get_regional_trends with a real DuckDB query.
"""

from functools import lru_cache
import pandas as pd


@lru_cache(maxsize=256)
def get_regional_trends(
    year: int,
    occupation=None,
    gdp_growth: float = 0.0,
    demand_shock: float = 0.0,
    skill_shock: float = 0.0,
) -> pd.DataFrame:
    """Demo data for the Regional trends page."""
    return pd.DataFrame(
        {
            "region_code": ["DE11", "PL12", "FR10", "ES30", "ITC4"],
            "region_label": ["Stuttgart", "Kraków", "Île-de-France", "Madrid", "Lombardia"],
            "supply": [120_000, 90_000, 150_000, 80_000, 110_000],
            "gap": [5_000, -2_000, 8_000, -1_000, 3_000],
            "ros": [0.12, 0.18, 0.11, 0.15, 0.11],
        }
    )
