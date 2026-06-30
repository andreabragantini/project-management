"""Legacy compatibility wrapper.

This file is kept for compatibility with old project usage.
Use `python -m project_management.main` for the current workflow.
"""

from pathlib import Path

from project_management.main import generate_all_figures


if __name__ == "__main__":
    generate_all_figures(Path("figures"), export_png=True)
    print("Cash-flow and portfolio charts generated in ./figures")
