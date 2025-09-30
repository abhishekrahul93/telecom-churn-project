
"""
Visualization utilities (matplotlib only; no seaborn).
Each function saves a single plot to the figures directory.
"""
import os
import matplotlib.pyplot as plt
import pandas as pd

def _ensure_dir(d: str):
    os.makedirs(d, exist_ok=True)

def plot_churn_by_contract(df: pd.DataFrame, outdir: str):
    _ensure_dir(outdir)
    rates = df.groupby("Contract")["Churn"].apply(lambda s: (s=="Yes").mean()).sort_values(ascending=False)
    plt.figure()
    rates.plot(kind="bar")
    plt.ylabel("Churn Rate")
    plt.title("Churn Rate by Contract Type")
    plt.tight_layout()
    plt.savefig(os.path.join(outdir, "churn_by_contract.png"))
    plt.close()

def plot_monthly_charges_hist(df: pd.DataFrame, outdir: str):
    _ensure_dir(outdir)
    plt.figure()
    df["MonthlyCharges"].plot(kind="hist", bins=30)
    plt.xlabel("Monthly Charges")
    plt.title("Distribution of Monthly Charges")
    plt.tight_layout()
    plt.savefig(os.path.join(outdir, "monthly_charges_hist.png"))
    plt.close()

def plot_tenure_vs_monthly(df: pd.DataFrame, outdir: str):
    _ensure_dir(outdir)
    plt.figure()
    plt.scatter(df["tenure"], df["MonthlyCharges"], alpha=0.6)
    plt.xlabel("Tenure (months)")
    plt.ylabel("Monthly Charges")
    plt.title("Tenure vs Monthly Charges")
    plt.tight_layout()
    plt.savefig(os.path.join(outdir, "tenure_vs_monthly_scatter.png"))
    plt.close()
