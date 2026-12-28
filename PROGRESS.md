# Project Development Tracker

Start Date: December 17, 2026

## Phase 1: Project Initialization

- [x] Verify development environment
- [x] Create GitHub repository
- [x] Clone repository locally
- [x] Configure Python 3.11 virtual environment
- [x] Create project directory structure
- [x] Configure and verify .gitignore
- [x] Initialize project documentation
- [x] Verify first GitHub push

## Phase 2: Data Engineering

- [x] Collect customer churn dataset
- [x] Validate dataset structure
- [x] Install initial dependencies
- [x] Implement reusable data loading module
- [x] Implement initial dataset validation
- [x] Write and execute 7 data loader tests
- [x] Perform exploratory data analysis
- [x] Identify hidden missing values
- [x] Analyze customer churn patterns
- [x] Generate 6 EDA visualizations
- [x] Implement 5 additional EDA tests
- [x] Implement reusable data cleaning module
- [x] Handle hidden missing values
- [x] Validate numerical ranges
- [x] Remove customer identifier
- [x] Encode target variable
- [x] Generate cleaned dataset
- [x] Implement 11 data cleaning tests
- [x] Verify all 23 automated tests
- [ ] Implement full categorical validation
- [ ] Build preprocessing pipeline
- [ ] Perform stratified train-test split

## Phase 3: Machine Learning

- [ ] Split training and testing data
- [ ] Train baseline model
- [ ] Train XGBoost and LightGBM models
- [ ] Evaluate model performance
- [ ] Integrate MLflow
- [ ] Perform hyperparameter tuning with Optuna
- [ ] Select and save best model pipeline

## Phase 4: Application Development

- [ ] Develop FastAPI backend
- [ ] Implement input validation
- [ ] Develop prediction endpoints
- [ ] Write automated tests
- [ ] Develop Gradio frontend
- [ ] Test frontend and backend integration

## Phase 5: MLOps and Deployment

- [ ] Create Dockerfile
- [ ] Build and test Docker image
- [ ] Configure GitHub Actions
- [ ] Configure AWS CLI
- [ ] Configure AWS ECR
- [ ] Deploy using AWS ECS
- [ ] Configure monitoring and logging
- [ ] Verify deployed application

## Phase 6: Final Documentation

- [ ] Add architecture diagram
- [ ] Document model evaluation results
- [ ] Add application screenshots
- [ ] Add deployment URL
- [ ] Complete final README

## Development Log

### December 17, 2026

- Verified Python, Git and Docker CLI.
- Created Python 3.11.9 virtual environment.
- Initialized project directory structure.
- Resolved incorrect .gitignore placement.
- Verified virtual environment exclusion.
- Initialized project documentation.

### December 19, 2026

- Verified first GitHub commit: 4c8091d.
- Downloaded IBM Telco Customer Churn dataset.
- Installed Pandas, NumPy, Matplotlib, Seaborn and Pytest.
- Verified dependency compatibility.
- Implemented src/data_loader.py.
- Implemented initial dataset validation.
- Verified 7,043 customer records and 21 columns.
- Verified 5,174 non-churn and 1,869 churn customers.
- Successfully executed all 7 automated tests in 1.78 seconds.
- Recorded installed dependency versions.

### December 20, 2026

- Completed exploratory data analysis.
- Identified 11 hidden missing values in TotalCharges.
- Verified that all affected customers have zero tenure.
- Identified customer churn patterns across contract types.
- Generated 6 EDA visualizations.
- Implemented 5 additional automated tests.
- Successfully executed 12/12 tests in 12.21 seconds.
- Identified a non-blocking Matplotlib deprecation warning.

### December 28, 2026

- Implemented src/data_cleaning.py.
- Converted TotalCharges into numerical values.
- Handled 11 missing charge values for zero-tenure customers.
- Implemented numerical range and missing value validation.
- Removed customerID from model features.
- Encoded Churn as a binary target variable.
- Generated cleaned dataset with 7,043 rows and 20 columns.
- Retained all customer records.
- Implemented 11 synthetic-data-based cleaning tests.
- Successfully executed all 23 automated tests.
- Verified that processed datasets are excluded from Git.
- Resolved Python virtual environment activation issue.
- Identified 2 existing non-blocking Matplotlib warnings.

## Pending Technical Tasks

- AWS CLI installation
- Docker engine verification
- Optional pip upgrade