from pathlib import Path

import numpy as np
import pandas as pd

from src.data_loader import load_data, validate_data


BASE_DIR = Path(__file__).resolve().parent.parent

PROCESSED_PATH = (
    BASE_DIR / "data" / "processed" / "cleaned_churn.csv"
)


def clean_data(df):

    validate_data(df)

    df = df.copy()

    # Convert numerical columns
    numeric_columns = [
        "SeniorCitizen",
        "tenure",
        "MonthlyCharges",
        "TotalCharges"
    ]

    for col in numeric_columns:
        df[col] = pd.to_numeric(
            df[col], errors="coerce"
        )

    # Handle blank charges for zero-tenure customers
    missing_charges = (
        df["TotalCharges"].isna()
        & (df["tenure"] == 0)
    )

    df.loc[missing_charges, "TotalCharges"] = 0

    # Check remaining missing values
    if df.isna().any().any():
        raise ValueError(
            "Unexpected missing values in dataset"
        )

    # Validate finite numerical values
    if not np.isfinite(df[numeric_columns]).all().all():
        raise ValueError("Invalid numerical values")

    # Validate numerical ranges
    if (df[numeric_columns] < 0).any().any():
        raise ValueError("Negative numerical values found")

    if not df["SeniorCitizen"].isin([0, 1]).all():
        raise ValueError("Invalid SeniorCitizen values")

    if (df["tenure"] % 1 != 0).any():
        raise ValueError("Tenure must be a whole number")

    # Remove customer identifier
    df = df.drop(columns=["customerID"])

    # Encode target variable
    df["Churn"] = df["Churn"].map({
        "Yes": 1,
        "No": 0
    }).astype(int)

    return df


def save_cleaned_data(df, file_path=PROCESSED_PATH):

    file_path = Path(file_path)

    file_path.parent.mkdir(
        parents=True, exist_ok=True
    )

    df.to_csv(file_path, index=False)

    print("Cleaned dataset saved to:", file_path)


if __name__ == "__main__":

    raw_df = load_data()

    cleaned_df = clean_data(raw_df)

    print("\n===== CLEANING SUMMARY =====")

    print("Original shape:", raw_df.shape)
    print("Cleaned shape:", cleaned_df.shape)

    print("\nData types:")
    print(cleaned_df.dtypes)

    print("\nMissing values:")
    print(cleaned_df.isna().sum())

    print("\nTarget distribution:")
    print(cleaned_df["Churn"].value_counts())

    save_cleaned_data(cleaned_df)

    print("\nData cleaning completed successfully!")