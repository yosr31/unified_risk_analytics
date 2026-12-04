# Customer Churn Project (Merged)

This package combines the existing customer-cleaning, EDA, clustering, and dashboard work with the churn-classification modeling notebook.

## Main files
- `Churn_Cleaning_Preprocessing.ipynb`: cleaning and preprocessing.
- `Churn_EDA.ipynb`: exploratory data analysis.
- `Churn_Clustering.ipynb`: K-Means customer segmentation.
- `Churn_Modeling.ipynb`: supervised churn classification and model comparison.
- `churn_dashboard.py` / `churn_dashboard.html`: dashboard.
- `Churn_Modelling.csv`: source dataset used by the modeling notebook.

## Modeling notebook
The modeling notebook compares Logistic Regression, Random Forest, Gradient Boosting, and HistGradientBoosting. It reports Accuracy, Precision, Recall, F1, ROC-AUC, cross-validation AUC, and a confusion matrix. The notebook selects the best model by ROC-AUC and then tunes the classification threshold for F1.

## Run
Install packages from `requirements.txt`, open `Churn_Modeling.ipynb` in Jupyter/Colab, and run its cells from top to bottom. The notebook reads `Churn_Modelling.csv` from the same `deliver/` directory.
