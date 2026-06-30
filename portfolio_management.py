"""Backward-compatible entry point for generating all project figures."""

from pathlib import Path

from project_management.main import generate_all_figures


if __name__ == "__main__":
    generate_all_figures(Path("figures"), export_png=True)
    print("Figures generated in ./figures")
