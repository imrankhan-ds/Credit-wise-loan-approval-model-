# 🏦 CreditWise – Loan Approval Prediction System

An end-to-end Machine Learning project that predicts loan approval outcomes based on applicants' personal, financial, and credit-related information.

## 🚀 Live Demo

[Click here to use CreditWise](https://creditwise-system-2026.streamlit.app/)

---

## 📌 Project Overview

CreditWise is a Machine Learning-based loan approval prediction application developed to analyse applicant information and predict whether a loan application is likely to be Approved or Rejected.

The project combines data analysis, classification algorithms, model evaluation, and an interactive Streamlit interface to demonstrate an end-to-end Machine Learning workflow.

Users can enter applicant details through the web application and receive a predicted loan outcome along with approval and rejection probabilities.

## 🎯 Project Objectives

- Develop a Machine Learning model for loan approval prediction.
- Analyse applicants' personal, financial, and credit-related information.
- Perform Exploratory Data Analysis (EDA).
- Implement and compare multiple classification algorithms.
- Evaluate model performance using classification metrics.
- Deploy the selected model through an interactive web application.

## 📊 Dataset Description

The dataset contains applicant information across the following categories.

**Personal Information**
- Age
- Gender
- Marital Status
- Dependents
- Education Level

**Financial Information**
- Applicant Income
- Co-applicant Income
- Savings
- Collateral Value
- Credit Score
- Existing Loans
- Debt-to-Income (DTI) Ratio

**Loan Information**
- Loan Amount
- Loan Term
- Loan Purpose
- Property Area
- Employment Status
- Employer Category

**Target Variable: Loan_Approved**
- 1 – Approved
- 0 – Rejected

## 🛠️ Technologies & Tools

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Data Manipulation | Pandas, NumPy |
| Data Visualization | Matplotlib, Seaborn |
| Machine Learning | Scikit-learn |
| Model Persistence | Joblib |
| Development Environment | Google Colab, VS Code |
| Web Application | Streamlit |
| Version Control | Git, GitHub |
| Deployment | Streamlit Community Cloud |

## ⚙️ Project Workflow

1. Data Loading and Understanding
2. Data Cleaning and Preprocessing
3. Exploratory Data Analysis (EDA)
4. Outlier Detection
5. Categorical Encoding
6. Train-Test Split
7. Feature Scaling
8. Model Building
9. Model Evaluation
10. Model Comparison
11. Best Model Selection
12. Model Saving using Joblib
13. Streamlit Application Development
14. Cloud Deployment

## 🤖 Machine Learning Models

Three classification algorithms were implemented and evaluated:

- Logistic Regression
- K-Nearest Neighbors (KNN)
- Naive Bayes

## 📈 Model Performance

| Algorithm | Accuracy | Precision | Recall | F1-Score |
|---|---:|---:|---:|---:|
| Logistic Regression | 86.50% | 78.33% | 77.05% | 77.69% |
| KNN | 76.00% | 62.75% | 52.46% | 57.14% |
| Naive Bayes | 86.50% | 80.36% | 73.77% | 76.92% |

## 🏆 Model Selection

Logistic Regression was selected as the final model because it achieved the best overall balance between Recall and F1-Score among the evaluated models.

**Final Model: Logistic Regression**

- Accuracy: 86.50%
- Precision: 78.33%
- Recall: 77.05%
- F1-Score: 77.69%

## 💻 Web Application

The project includes an interactive web application developed using Streamlit.

**Application Features:**
- Personal information input.
- Financial information input.
- Loan application details.
- Machine Learning-based loan prediction.
- Approval and rejection probability display.
- User-friendly interface.

### Live Application

[Launch CreditWise Loan System](https://creditwise-system-2026.streamlit.app/)

### Application Preview

![CreditWise Dashboard](screenshots/creditwise-dashboard.png)

## 📂 Project Structure

```text
Credit-wise-loan-approval-model-/
│
├── main.py
├── creditwise_model.pkl
├── requirements.txt
├── README.md
├── loan_approval_data.csv
├── Credit_wise_loan_system.ipynb
└── screenshots/
    └── creditwise-dashboard.png
