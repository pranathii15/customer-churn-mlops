import pandas as pd
import pytest

from src.data_cleaning import (
    clean_data,
    save_cleaned_data
)


@pytest.fixture
def sample_data():

    return pd.DataFrame({
        "customerID": ["C001", "C002"],
        "gender": ["Female", "Male"],
        "SeniorCitizen": [0, 1],
        "Partner": ["Yes", "No"],
        "Dependents": ["No", "No"],
        "tenure": [0, 10],
        "PhoneService": ["Yes", "Yes"],
        "MultipleLines": ["No", "Yes"],
        "InternetService": ["DSL", "Fiber optic"],
        "OnlineSecurity": ["No", "Yes"],
        "OnlineBackup": ["No", "Yes"],
        "DeviceProtection": ["No", "Yes"],
        "TechSupport": ["No", "Yes"],
        "StreamingTV": ["No", "Yes"],
        "StreamingMovies": ["No", "Yes"],
        "Contract": ["Month-to-month", "One year"],
        "PaperlessBilling": ["Yes", "No"],
        "PaymentMethod": [
            "Electronic check",
            "Mailed check"
        ],
        "MonthlyCharges": [30.0, 60.0],
        "TotalCharges": [" ", "600.0"],
        "Churn": ["No", "Yes"]
    })


def test_cleaned_shape(sample_data):

    result = clean_data(sample_data)

    assert result.shape == (2, 20)


def test_customer_id_removed(sample_data):

    result = clean_data(sample_data)

    assert "customerID" not in result.columns


def test_total_charges_numeric(sample_data):

    result = clean_data(sample_data)

    assert pd.api.types.is_numeric_dtype(
        result["TotalCharges"]
    )


def test_missing_charges_handled(sample_data):

    result = clean_data(sample_data)

    assert result.loc[0, "TotalCharges"] == 0


def test_no_missing_values(sample_data):

    result = clean_data(sample_data)

    assert result.isna().sum().sum() == 0


def test_target_encoding(sample_data):

    result = clean_data(sample_data)

    assert result["Churn"].tolist() == [0, 1]


def test_original_data_unchanged(sample_data):

    original = sample_data.copy(deep=True)

    clean_data(sample_data)

    pd.testing.assert_frame_equal(
        sample_data, original
    )


def test_unexpected_missing_charges(sample_data):

    sample_data.loc[1, "TotalCharges"] = " "

    with pytest.raises(ValueError):
        clean_data(sample_data)


def test_negative_charges(sample_data):

    sample_data.loc[1, "MonthlyCharges"] = -50

    with pytest.raises(ValueError):
        clean_data(sample_data)


def test_invalid_senior_citizen(sample_data):

    sample_data.loc[0, "SeniorCitizen"] = 3

    with pytest.raises(ValueError):
        clean_data(sample_data)


def test_save_cleaned_data(sample_data, tmp_path):

    result = clean_data(sample_data)

    file_path = tmp_path / "cleaned.csv"

    save_cleaned_data(result, file_path)

    assert file_path.is_file()

    saved_df = pd.read_csv(file_path)

    assert saved_df.shape == result.shape