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

## Project Status

Under active development.

The project is being implemented incrementally with testing and version control at every major milestone.

Refer to PROGRESS.md for the development roadmap.