# Risk Analytics Hub — Combined Project

This project combines two independent analytics applications under one Streamlit interface:

1. **Customer Churn Intelligence** — customer exploration, saved K-Means segment assignments, cluster profiles and churn-risk visualisations.
2. **Loan Default** — original Streamlit loan dashboard, saved prediction model, individual applicant scoring, batch CSV scoring and model diagnostics.

## Run locally

Use Python 3.12 (recommended because the saved loan model was serialized with scikit-learn 1.9.1).

```bash
python -m venv .venv
# Windows:
.venv\\Scripts\\activate
# macOS/Linux:
source .venv/bin/activate

pip install -r requirements.txt
streamlit run app.py
```

Streamlit opens the combined home page. Select **Customer Churn** or **Loan Default** from the home page or the sidebar pages menu.

## Project structure

- `app.py` — unified home page and navigation
- `pages/1_Customer_Churn.py` — churn dashboard
- `pages/2_Loan_Default.py` — original loan-default application
- `loan_core.py`, `loan_charts.py`, `loan_tables.py` — loan model and dashboard logic
- `loan_model.joblib`, `loan_clean.csv` — saved loan model and dataset
- `churn_assets/deliver/` — original churn notebooks, datasets, cluster assignments, profiles and project outputs

## Notes

- The churn dashboard reads the precomputed customer clusters and cluster profiles from the supplied churn project. It does not retrain the K-Means model during dashboard use.
- The loan application and its model pipeline are preserved from the supplied loan-default app.
- This is an academic demonstration, not a production credit decision system. Do not use predictions as the sole basis for lending decisions.
