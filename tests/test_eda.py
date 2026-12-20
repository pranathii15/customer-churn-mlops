import pandas as pd

from src.data_loader import load_data
from src import eda


def test_hidden_missing_values():
    df = load_data()

    charges = pd.to_numeric(
        df["TotalCharges"], errors="coerce"
    )

    assert charges.isna().sum() == 11


def test_missing_charges_tenure():
    df = load_data()

    charges = pd.to_numeric(
        df["TotalCharges"], errors="coerce"
    )

    affected = df.loc[charges.isna()]

    assert (affected["tenure"] == 0).all()


def test_churn_percentage():
    df = load_data()

    churn_rate = (df["Churn"] == "Yes").mean()

    assert round(churn_rate * 100, 2) == 26.54


def test_visualizations(tmp_path, monkeypatch):
    df = load_data()

    monkeypatch.setattr(
        eda, "FIGURES_DIR", tmp_path
    )

    eda.create_visualizations(df)

    expected_files = [
        "churn_distribution.png",
        "contract_vs_churn.png",
        "monthly_charges_vs_churn.png",
        "tenure_vs_churn.png",
        "internet_service_vs_churn.png",
        "correlation_heatmap.png"
    ]

    for filename in expected_files:
        file_path = tmp_path / filename

        assert file_path.is_file()
        assert file_path.stat().st_size > 0


def test_original_data_unchanged(tmp_path, monkeypatch):
    df = load_data()
    original = df.copy(deep=True)

    monkeypatch.setattr(
        eda, "FIGURES_DIR", tmp_path
    )

    eda.create_visualizations(df)

    pd.testing.assert_frame_equal(df, original)