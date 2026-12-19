from pathlib import Path

import pandas as pd


BASE_DIR = Path(__file__).resolve().parent.parent
DATA_PATH = BASE_DIR / "data" / "raw" / "telco_customer_churn.csv"


def load_data(file_path=DATA_PATH):
    file_path = Path(file_path)

    if not file_path.is_file():
        raise FileNotFoundError(f"Dataset not found: {file_path}")

    df = pd.read_csv(file_path)

    if df.empty:
        raise ValueError("Dataset is empty")

    return df


def validate_data(df):
    required_columns = [
        "customerID", "gender", "SeniorCitizen",
        "Partner", "Dependents", "tenure",
        "PhoneService", "MultipleLines",
        "InternetService", "OnlineSecurity",
        "OnlineBackup", "DeviceProtection",
        "TechSupport", "StreamingTV",
        "StreamingMovies", "Contract",
        "PaperlessBilling", "PaymentMethod",
        "MonthlyCharges", "TotalCharges", "Churn"
    ]

    missing = [
        col for col in required_columns
        if col not in df.columns
    ]

    if missing:
        raise ValueError(f"Missing columns: {missing}")

    if df["Churn"].isna().any():
        raise ValueError("Missing values in target column")

    if not df["Churn"].isin(["Yes", "No"]).all():
        raise ValueError("Invalid values in target column")

    if df["customerID"].isna().any():
        raise ValueError("Missing customer IDs")

    if df["customerID"].duplicated().any():
        raise ValueError("Duplicate customer IDs found")

    print("Data validation passed")

    return True


if __name__ == "__main__":
    df = load_data()

    validate_data(df)

    print("\nDataset shape:", df.shape)
    print("\nFirst five records:")
    print(df.head())

    print("\nChurn distribution:")
    print(df["Churn"].value_counts())

    print("\nMissing values:")
    print(df.isnull().sum())

    print("\nDuplicate rows:", df.duplicated().sum())