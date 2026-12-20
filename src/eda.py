from pathlib import Path

import pandas as pd
import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import seaborn as sns

from src.data_loader import load_data, validate_data


BASE_DIR = Path(__file__).resolve().parent.parent
FIGURES_DIR = BASE_DIR / "reports" / "figures"

FIGURES_DIR.mkdir(parents=True, exist_ok=True)

sns.set_theme(style="whitegrid")


def save_plot(filename):
    plt.tight_layout()
    plt.savefig(FIGURES_DIR / filename, dpi=150)
    plt.close()

    print(f"Saved: {filename}")


def analyze_data(df):

    print("\n===== DATASET OVERVIEW =====")
    print("Shape:", df.shape)

    print("\n===== DATA TYPES =====")
    print(df.dtypes)

    print("\n===== MISSING VALUES =====")
    print(df.isnull().sum())

    print("\n===== DUPLICATE ROWS =====")
    print(df.duplicated().sum())

    print("\n===== NUMERICAL STATISTICS =====")
    print(df.describe())

    print("\n===== HIDDEN MISSING VALUES =====")

    total_charges = pd.to_numeric(
        df["TotalCharges"], errors="coerce"
    )

    print("Invalid or missing TotalCharges:",
          total_charges.isna().sum())

    print("\nAffected customers:")
    print(
        df.loc[
            total_charges.isna(),
            ["customerID", "tenure", "TotalCharges"]
        ]
    )

    print("\n===== CHURN PERCENTAGE =====")
    print(df["Churn"].value_counts(normalize=True) * 100)

    print("\n===== CHURN BY CONTRACT =====")
    print(
        pd.crosstab(
            df["Contract"],
            df["Churn"],
            normalize="index"
        ) * 100
    )


def create_visualizations(df):

    df = df.copy()

    df["TotalCharges"] = pd.to_numeric(
        df["TotalCharges"], errors="coerce"
    )

    # 1. Churn distribution
    plt.figure(figsize=(7, 5))
    sns.countplot(data=df, x="Churn")
    plt.title("Customer Churn Distribution")
    save_plot("churn_distribution.png")

    # 2. Contract type vs churn rate
    contract_rate = (
        df.groupby("Contract")["Churn"]
        .apply(lambda x: (x == "Yes").mean() * 100)
        .reset_index(name="ChurnRate")
    )

    plt.figure(figsize=(8, 5))
    sns.barplot(
        data=contract_rate,
        x="Contract",
        y="ChurnRate"
    )
    plt.title("Churn Rate by Contract Type")
    plt.ylabel("Churn Rate (%)")
    save_plot("contract_vs_churn.png")

    # 3. Monthly charges vs churn
    plt.figure(figsize=(8, 5))
    sns.boxplot(
        data=df,
        x="Churn",
        y="MonthlyCharges"
    )
    plt.title("Monthly Charges vs Churn")
    save_plot("monthly_charges_vs_churn.png")

    # 4. Tenure distribution
    plt.figure(figsize=(9, 5))
    sns.histplot(
        data=df,
        x="tenure",
        hue="Churn",
        bins=30,
        multiple="layer",
        stat="density",
        common_norm=False
    )
    plt.title("Customer Tenure vs Churn")
    save_plot("tenure_vs_churn.png")

    # 5. Internet service vs churn rate
    internet_rate = (
        df.groupby("InternetService")["Churn"]
        .apply(lambda x: (x == "Yes").mean() * 100)
        .reset_index(name="ChurnRate")
    )

    plt.figure(figsize=(8, 5))
    sns.barplot(
        data=internet_rate,
        x="InternetService",
        y="ChurnRate"
    )
    plt.title("Churn Rate by Internet Service")
    plt.ylabel("Churn Rate (%)")
    save_plot("internet_service_vs_churn.png")

    # 6. Numerical correlation heatmap
    df["ChurnNumeric"] = df["Churn"].map({
        "Yes": 1,
        "No": 0
    })

    numeric_columns = [
        "SeniorCitizen",
        "tenure",
        "MonthlyCharges",
        "TotalCharges",
        "ChurnNumeric"
    ]

    plt.figure(figsize=(9, 6))
    sns.heatmap(
        df[numeric_columns].corr(),
        annot=True,
        cmap="coolwarm",
        fmt=".2f"
    )
    plt.title("Numerical Feature Correlation")
    save_plot("correlation_heatmap.png")


if __name__ == "__main__":

    df = load_data()

    validate_data(df)

    analyze_data(df)

    create_visualizations(df)

    print("\nEDA completed successfully!")
    print("Reports saved to:", FIGURES_DIR)