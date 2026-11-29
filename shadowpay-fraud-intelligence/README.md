# ShadowPay — Payment Fraud Intelligence Engine

A portfolio project that simulates a payment-fraud intelligence platform. It generates synthetic transaction data, engineers behavioral/risk features, trains fraud classifiers, produces explainable risk scores, and exposes the result through a Streamlit dashboard.

## Pipeline
Synthetic transactions → preprocessing → feature engineering → ML model → risk engine → dashboard

## Features
- Synthetic payment transaction generation
- Class-imbalance-aware fraud modeling
- Logistic Regression and Random Forest comparison
- Explainable risk reasons
- Transaction-level risk scoring
- Streamlit analytics dashboard

## Run

From the inner `shadowpay-fraud-intelligence/` directory (the directory containing `src/` and `dashboard/`), use an isolated Python environment. Run the generator before training and training before opening the dashboard.

```bash
pip install -r requirements.txt
python src/generate_data.py
python src/train_model.py
streamlit run dashboard/app.py
```

## Evaluation
The training script uses a stratified 80/20 random holdout (seed 42), balanced class weights, ROC-AUC and a classification report at a 0.5 threshold. These synthetic-label metrics do not establish real-world fraud performance.

## Note
This project uses synthetic data and is intended for educational/portfolio use. It does not make real financial decisions.

## Regression test

From the inner project directory, run `python -m unittest discover -s tests -v` after installing the requirements. The generator test checks importability, deterministic output, identifier uniqueness and selected feature bounds. Generated test data is isolated in a temporary directory; existing training data is not overwritten.
