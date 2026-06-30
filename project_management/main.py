from __future__ import annotations

import argparse
from pathlib import Path

from project_management.data_loader import load_cashflow_data, load_portfolio_projects
from project_management.figures import (
    plot_cash_flows,
    plot_cashflows_vs_cashbalance,
    plot_cashflows_vs_cashbalance_year,
    plot_project_portfolio,
)


def generate_all_figures(output_dir: Path, export_png: bool = True) -> None:
    output_dir.mkdir(parents=True, exist_ok=True)

    portfolio_df = load_portfolio_projects()
    plot_project_portfolio(portfolio_df, output_dir, export_png=export_png)

    cashflow_data = load_cashflow_data()

    for project in cashflow_data["monthly_projects"]:
        plot_cash_flows(
            name=project["name"],
            cash_flows=project["cash_flows"],
            start_year=project["start_year"],
            start_month=project["start_month"],
            output_dir=output_dir,
            export_png=export_png,
        )

    core = cashflow_data["comparisons"]["core_projects"]
    plot_cashflows_vs_cashbalance(
        name=core["name"],
        cash_flows=core["cash_flows"],
        cash_balance=core["cash_balance"],
        start_year=core["start_year"],
        start_month=core["start_month"],
        output_dir=output_dir,
        export_png=export_png,
    )

    yearly = cashflow_data["comparisons"]["full_portfolio_yearly"]
    plot_cashflows_vs_cashbalance_year(
        name=yearly["name"],
        cash_flows=yearly["cash_flows"],
        cash_balance=yearly["cash_balance"],
        start_year=yearly["start_year"],
        output_dir=output_dir,
        export_png=export_png,
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Generate portfolio and cash-flow figures.")
    parser.add_argument("--output-dir", default="figures", help="Directory where figures are written")
    parser.add_argument("--skip-png", action="store_true", help="Skip PNG export and only write HTML files")
    args = parser.parse_args()

    generate_all_figures(Path(args.output_dir), export_png=not args.skip_png)
