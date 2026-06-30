from __future__ import annotations

from datetime import datetime
from pathlib import Path
from typing import Iterable

import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots


def _safe_filename(label: str) -> str:
    return label.replace(" ", "_")


def _monthly_dates(start_year: int, start_month: int, points: int) -> list[datetime]:
    return pd.date_range(
        start=f"{start_year}-{start_month:02d}-01",
        periods=points,
        freq="MS",
    ).to_pydatetime().tolist()


def _yearly_dates(start_year: int, points: int) -> list[datetime]:
    return pd.date_range(
        start=f"{start_year}-01-01",
        periods=points,
        freq="YS",
    ).to_pydatetime().tolist()


def _save_figure(fig: go.Figure, html_path: Path, png_path: Path | None = None) -> None:
    html_path.parent.mkdir(parents=True, exist_ok=True)
    fig.write_html(str(html_path))
    if png_path is not None:
        try:
            fig.write_image(str(png_path), engine="kaleido", scale=2)
        except Exception:
            # PNG export is optional when Kaleido or browser deps are unavailable.
            pass


def _output_paths(output_dir: Path, base_name: str, export_png: bool) -> tuple[Path, Path | None]:
    html_path = output_dir / "interactive" / f"{base_name}.html"
    png_path = (output_dir / "images" / f"{base_name}.png") if export_png else None
    return html_path, png_path


def plot_project_portfolio(df: pd.DataFrame, output_dir: Path, export_png: bool = True) -> None:
    fig = px.scatter(
        df,
        x="Risk",
        y="StrategicAlignment",
        size="ProfitabilityScale",
        color="ProfitabilityScale",
        hover_name="Project",
        size_max=60,
        color_continuous_scale="Viridis",
        text="Project",
        labels={"StrategicAlignment": "Strategic Alignment"},
        title="Project Portfolio Evaluation",
    )

    fig.update_traces(textposition="top center", marker=dict(line=dict(width=1, color="white")))
    fig.update_layout(template="plotly_white", width=980, height=640)

    html_path, png_path = _output_paths(output_dir, "project_portfolio_evaluation", export_png)
    _save_figure(fig, html_path, png_path)


def plot_cash_flows(name: str, cash_flows: Iterable[float], start_year: int, start_month: int, output_dir: Path, export_png: bool = True) -> None:
    values = np.array(list(cash_flows), dtype=float)
    n_points = len(values)
    dates = _monthly_dates(start_year, start_month, n_points)

    fig = make_subplots(specs=[[{"secondary_y": False}]])
    fig.add_trace(go.Scatter(x=dates, y=values, mode="markers", name="Data"), secondary_y=False)
    fig.add_trace(go.Scatter(x=dates, y=values, mode="lines", name="Trend"), secondary_y=False)

    fig.add_trace(
        go.Scatter(
            x=dates,
            y=np.maximum(values, 0),
            fill="tozeroy",
            fillcolor="rgba(44, 160, 44, 0.20)",
            mode="none",
            name="Positive Cash Flow",
            showlegend=False,
        ),
        secondary_y=False,
    )
    fig.add_trace(
        go.Scatter(
            x=dates,
            y=np.minimum(values, 0),
            fill="tozeroy",
            fillcolor="rgba(214, 39, 40, 0.20)",
            mode="none",
            name="Negative Cash Flow",
            showlegend=False,
        ),
        secondary_y=False,
    )

    fig.update_xaxes(title_text="Date", type="date")
    fig.update_yaxes(title_text="Cash Flow")
    fig.update_layout(title=f"Cash Flows Over Time: {name}", hovermode="x unified", template="plotly_white", width=1100, height=650)

    filename = f"cash_flows_{_safe_filename(name)}"
    html_path, png_path = _output_paths(output_dir, filename, export_png)
    _save_figure(fig, html_path, png_path)


def plot_cashflows_vs_cashbalance(name: str, cash_flows: Iterable[float], cash_balance: Iterable[float], start_year: int, start_month: int, output_dir: Path, export_png: bool = True) -> None:
    flows = np.array(list(cash_flows), dtype=float)
    balance = np.array(list(cash_balance), dtype=float)
    dates = _monthly_dates(start_year, start_month, len(flows))

    fig = make_subplots(specs=[[{"secondary_y": True}]])
    fig.add_trace(go.Bar(x=dates, y=flows, name="Cash Flows", marker_color="#1f77b4", opacity=0.7), secondary_y=False)
    fig.add_trace(go.Scatter(x=dates, y=balance, mode="lines+markers", name="Cash Balance", line=dict(color="#2ca02c", width=3)), secondary_y=True)

    fig.update_xaxes(title_text="Date", type="date")
    fig.update_yaxes(title_text="Cash Flows", secondary_y=False)
    fig.update_yaxes(title_text="Cash Balance", secondary_y=True)
    fig.update_layout(title="Cash Flows vs Cash Balance", template="plotly_white", hovermode="x unified", width=1100, height=650)

    html_path, png_path = _output_paths(output_dir, name, export_png)
    _save_figure(fig, html_path, png_path)


def plot_cashflows_vs_cashbalance_year(name: str, cash_flows: Iterable[float], cash_balance: Iterable[float], start_year: int, output_dir: Path, export_png: bool = True) -> None:
    flows = np.array(list(cash_flows), dtype=float)
    balance = np.array(list(cash_balance), dtype=float)
    dates = _yearly_dates(start_year, len(flows))

    fig = make_subplots(specs=[[{"secondary_y": True}]])
    fig.add_trace(go.Scatter(x=dates, y=flows, mode="lines+markers", name="Annual Cash Flows", line=dict(color="#ff7f0e")), secondary_y=False)
    fig.add_trace(go.Scatter(x=dates, y=balance, mode="lines+markers", name="Annual Cash Balance", line=dict(color="#2ca02c", width=3)), secondary_y=True)

    fig.update_xaxes(title_text="Year", type="date")
    fig.update_yaxes(title_text="Annual Cash Flows", secondary_y=False)
    fig.update_yaxes(title_text="Annual Cash Balance", secondary_y=True)
    fig.update_layout(title="Cash Flows vs Cash Balance by Year", template="plotly_white", hovermode="x unified", width=1100, height=650)

    html_path, png_path = _output_paths(output_dir, name, export_png)
    _save_figure(fig, html_path, png_path)
