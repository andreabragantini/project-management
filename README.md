# Project Portfolio Management Visualizer

A Python project for evaluating project portfolio risk/strategy and visualizing project cash flows.

## Project Structure

- [project_management/main.py](project_management/main.py): Main entry point for generating all figures.
- [project_management/data_loader.py](project_management/data_loader.py): Input data loading layer.
- [project_management/figures.py](project_management/figures.py): Plotting and figure export logic.
- [data/portfolio_projects.csv](data/portfolio_projects.csv): Portfolio score matrix.
- [data/cash_flows.json](data/cash_flows.json): Cash flow and cash balance datasets.
- [figures](figures): Generated HTML/PNG output files.

## Setup

1. Create a virtual environment:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

2. Install dependencies:

```powershell
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

## Usage

Generate all portfolio and cash-flow visualizations:

```powershell
python -m project_management.main
```

Optional flags:

```powershell
python -m project_management.main --output-dir figures --skip-png
```

Legacy commands still work:

```powershell
python portfolio_management.py
python cash_flow_chart.py
```

## Run Tests

```powershell
pytest -q
```

## Generated Outputs

Running the generator creates files under:

- [figures/interactive](figures/interactive): Interactive Plotly HTML charts.
- [figures/images](figures/images): PNG exports for quick preview and embedding in markdown.

### Figure Guide

- [project_portfolio_evaluation.png](figures/images/project_portfolio_evaluation.png): Bubble chart comparing project `Risk` vs `StrategicAlignment`, with bubble size/color representing `ProfitabilityScale`.
- [cash_flows_Dewsbury_Power_Plant.png](figures/images/cash_flows_Dewsbury_Power_Plant.png): Monthly cash-flow timeline for Dewsbury Power Plant, highlighting positive and negative periods.
- [cash_flows_Halic_Bridge.png](figures/images/cash_flows_Halic_Bridge.png): Monthly cash-flow timeline for Halic Bridge.
- [cash_flows_Muskrat_Falls.png](figures/images/cash_flows_Muskrat_Falls.png): Monthly cash-flow timeline for Muskrat Falls.
- [cash_flows_Aggregated_Cash_Flow.png](figures/images/cash_flows_Aggregated_Cash_Flow.png): Combined monthly cash-flow profile across selected projects.
- [cash_flows_Aggregated_Cash_Balance.png](figures/images/cash_flows_Aggregated_Cash_Balance.png): Combined monthly cash-balance trend across selected projects.
- [cashflows_vs_cashbalance.png](figures/images/cashflows_vs_cashbalance.png): Side-by-side monthly comparison of cash flows (bars) and cash balance (line).
- [cashflows_vs_cashbalance_year.png](figures/images/cashflows_vs_cashbalance_year.png): Yearly comparison of annual cash flows and annual cash balance.

## Notes for GitHub Portfolio

- Keep generated figures in [figures](figures) for visual preview on the repo page.
- Add a few screenshots of the interactive charts from [figures/interactive](figures/interactive).
- Consider adding CI later (GitHub Actions) to run tests automatically.
