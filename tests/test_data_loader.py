import pandas as pd
import pytest

from src.data_loader import load_data, validate_data


def test_load_data():
    df = load_data()

    assert isinstance(df, pd.DataFrame)
    assert not df.empty


def test_dataset_shape():
    df = load_data()

    assert df.shape == (7043, 21)


def test_valid_data():
    df = load_data()

    assert validate_data(df) is True


def test_missing_file():
    with pytest.raises(FileNotFoundError):
        load_data("missing_file.csv")


def test_missing_column():
    df = load_data()
    df = df.drop(columns=["Churn"])

    with pytest.raises(ValueError):
        validate_data(df)


def test_invalid_target():
    df = load_data()
    df.loc[0, "Churn"] = "Invalid"

    with pytest.raises(ValueError):
        validate_data(df)


def test_duplicate_customer():
    df = load_data()
    df = pd.concat([df, df.iloc[[0]]], ignore_index=True)

    with pytest.raises(ValueError):
        validate_data(df)