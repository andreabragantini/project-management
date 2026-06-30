from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import pandas as pd


ROOT_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT_DIR / "data"


def load_portfolio_projects(path: Path | None = None) -> pd.DataFrame:
    """Load project portfolio scoring data from CSV."""
    csv_path = path or (DATA_DIR / "portfolio_projects.csv")
    return pd.read_csv(csv_path)


def load_cashflow_data(path: Path | None = None) -> dict[str, Any]:
    """Load all cash flow datasets from JSON."""
    json_path = path or (DATA_DIR / "cash_flows.json")
    with json_path.open("r", encoding="utf-8") as file:
        return json.load(file)
