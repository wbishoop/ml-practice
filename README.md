# ML Practice

Small from-scratch machine learning exercises (no scikit-learn — just NumPy),
implementing linear regression basics.

## Contents

- `linear_regression_cost_function.py` — implements the mean-squared-error
  cost function for linear regression from scratch and compares two candidate
  `(w, b)` parameter pairs on a toy house-price-vs-area dataset.
- `gradient_descent.py` — implements `compute_cost`, `compute_gradient`, and
  `gradient_descent` from scratch, then fits a line to a toy
  study-hours-vs-exam-score dataset and plots the result.

## Run

```bash
pip install numpy matplotlib
python linear_regression_cost_function.py
python gradient_descent.py
```
