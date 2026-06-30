from project_management.data_loader import load_cashflow_data, load_portfolio_projects


def test_portfolio_projects_loads() -> None:
    df = load_portfolio_projects()
    assert not df.empty
    assert {"Project", "Risk", "ProfitabilityScale", "StrategicAlignment"}.issubset(df.columns)


def test_cashflow_json_loads() -> None:
    payload = load_cashflow_data()
    assert "monthly_projects" in payload
    assert "comparisons" in payload
    assert len(payload["monthly_projects"]) > 0
