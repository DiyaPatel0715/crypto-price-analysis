# Crypto Price Direction Prediction (Bitcoin)

## Overview
This project predicts whether Bitcoin’s price will go **up or down the next day** using historical market data and technical indicators.

Instead of predicting exact prices, the problem is framed as a **binary classification task**, which is more stable and realistic for financial data.

---

## Data Source
- Data fetched using the `yfinance` API
- Asset: **BTC-USD**
- Time range: **2018 onwards**

---

## Features Used
- **Closing Price**
- **Trading Volume**
- **Relative Strength Index (RSI)**

RSI is a widely used technical indicator that helps identify overbought and oversold conditions.

---

## Target Variable
- **Direction**
  - `1` → Price goes **up** the next day
  - `0` → Price goes **down or stays the same**

---

## Model
- **Logistic Regression**
- Time-series safe train-test split (`shuffle=False`)
- Feature scaling using `StandardScaler`

This model was chosen for its simplicity, interpretability, and suitability as a baseline for financial classification tasks.

---

## Evaluation
- Metric: **Accuracy**
- Baseline comparison included
- Confusion matrix and classification report used for deeper analysis
- Feature coefficients analyzed for interpretability

The model achieves accuracy close to the baseline, highlighting the difficulty of predicting financial markets using simple indicators.

---

## Why Direction Instead of Price?
Predicting exact prices is highly noisy and unrealistic due to market volatility.  
Direction prediction is more stable and aligns better with real-world trading decisions.

---

## Tools & Libraries
- Python
- pandas, numpy
- scikit-learn
- yfinance
- matplotlib
- Jupyter Notebook

---

## Project Structure
- `notebooks/` → Data exploration and feature engineering
- `src/` → Modular ML pipeline (data loading, features, training)
