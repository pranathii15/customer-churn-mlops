# Customer Churn Prediction and MLOps System

## Overview

An end-to-end machine learning and MLOps project designed to predict customer churn using customer demographics, subscription details, and service usage patterns.

The project aims to cover the complete machine learning lifecycle, from data collection and preprocessing to model training, experiment tracking, API development, containerization, and cloud deployment.

## Objectives

- Build a reliable customer churn prediction model.
- Develop reusable data preprocessing and training pipelines.
- Track machine learning experiments using MLflow.
- Optimize model performance using Optuna.
- Serve predictions through a FastAPI REST API.
- Develop an interactive Gradio interface.
- Containerize the application using Docker.
- Automate testing and deployment using GitHub Actions.
- Deploy the application on AWS.

## Planned Technology Stack

| Category | Technologies |
|---|---|
| Programming | Python 3.11 |
| Data Processing | Pandas, NumPy |
| Visualization | Matplotlib, Seaborn |
| Data Validation | Great Expectations |
| Machine Learning | Scikit-learn, XGBoost, LightGBM |
| Experiment Tracking | MLflow |
| Hyperparameter Tuning | Optuna |
| Backend | FastAPI, Pydantic |
| Frontend | Gradio |
| Testing | Pytest |
| Containerization | Docker |
| CI/CD | GitHub Actions |
| Cloud | AWS ECR, ECS, CloudWatch |
| Version Control | Git, GitHub |

## Project Structure

```text
customer-churn-mlops/
├── app/
├── configs/
├── data/
│   ├── raw/
│   └── processed/
├── models/
├── notebooks/
├── scripts/
├── src/
├── tests/
├── .gitignore
├── README.md
├── requirements.txt
└── PROGRESS.md
```
## Dataset

The project uses the IBM Telco Customer Churn dataset.

Source: https://www.kaggle.com/datasets/blastchar/telco-customer-churn

- Total customer records: 7,043
- Total columns: 21
- Target variable: Churn
- Churn customers: 1,869 (26.54%)
- Non-churn customers: 5,174 (73.46%)

Download the dataset and place it at:

`data/raw/telco_customer_churn.csv`

The raw dataset is excluded from version control.

## Local Setup

Create a Python 3.11 virtual environment and install dependencies:

```bash
pip install -r requirements.txt
```

## Data Validation

Run the data loading and validation module:

```bash
python -m src.data_loader
```
## Exploratory Data Analysis

EDA was performed using Pandas, Matplotlib and Seaborn to understand customer behavior, identify data quality issues and investigate factors associated with churn.

### Key Findings

| Metric | Result |
|---|---:|
| Total customers | 7,043 |
| Overall churn rate | 26.54% |
| Customer retention rate | 73.46% |
| Average tenure | 32.37 months |
| Hidden missing values | 11 |
| Duplicate records | 0 |
| Month-to-month contract churn | 42.71% |
| One-year contract churn | 11.27% |
| Two-year contract churn | 2.83% |

### Churn Distribution

![Churn Distribution](reports/figures/churn_distribution.png)

### Contract Type vs Churn

![Contract vs Churn](reports/figures/contract_vs_churn.png)

### Monthly Charges vs Churn

![Monthly Charges](reports/figures/monthly_charges_vs_churn.png)

### Customer Tenure vs Churn

![Customer Tenure](reports/figures/tenure_vs_churn.png)

### Internet Service vs Churn

![Internet Service](reports/figures/internet_service_vs_churn.png)

### Feature Correlation

![Correlation Heatmap](reports/figures/correlation_heatmap.png)

### Reproduce the Analysis

```bash
python -m src.eda
```

All visualizations are generated and stored in `reports/figures/`.


## Testing

Run automated tests:

```bash
python -m pytest tests/ -v
```
### Automated Test Results

| Module | Tests Passed |
|---|---:|
| Data Loading and Validation | 7/7 |
| Exploratory Data Analysis | 5/5 |
| Data Cleaning | 11/11 |
| Total | 23/23 |

All automated tests passed successfully.

## Project Status

Under active development.

The project is being implemented incrementally with testing and version control at every major milestone.

Refer to PROGRESS.md for the development roadmap.

## Data Cleaning

A reusable data cleaning pipeline prepares the raw customer dataset for machine learning.

### Cleaning Operations

- Convert numerical features into appropriate data types.
- Handle hidden missing values in TotalCharges.
- Validate missing, negative and infinite numerical values.
- Validate customer tenure and SeniorCitizen values.
- Remove customer identifiers from model features.
- Encode the target variable as binary values.
- Preserve the original raw dataset.

### Cleaning Results

| Metric | Result |
|---|---:|
| Original dataset shape | 7043 x 21 |
| Cleaned dataset shape | 7043 x 20 |
| Input features | 19 |
| Missing values handled | 11 |
| Remaining missing values | 0 |
| Customer records retained | 100% |

Missing TotalCharges values for zero-tenure customers are replaced with zero based on a documented domain assumption.

### Run Data Cleaning

```bash
python -m src.data_cleaning
```

The cleaned dataset is saved locally at:

`data/processed/cleaned_churn.csv`

Raw and processed datasets are excluded from version control.