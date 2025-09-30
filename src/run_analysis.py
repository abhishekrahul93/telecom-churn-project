
"""
End-to-end runner: loads config, cleans data, runs EDA, and writes figures & key metrics.
"""
import os, yaml, pandas as pd
from data_cleaning import clean_dataset
from eda import churn_rate, churn_by_category, basic_correlations
from visualization import plot_churn_by_contract, plot_monthly_charges_hist, plot_tenure_vs_monthly

ROOT = os.path.dirname(os.path.dirname(__file__))

def load_config():
    with open(os.path.join(ROOT, "config", "config.yaml"), "r") as f:
        return yaml.safe_load(f)

def main():
    cfg = load_config()
    raw_path = os.path.join(ROOT, cfg["raw_data_path"])
    out_processed = os.path.join(ROOT, cfg["processed_data_path"])
    figdir = os.path.join(ROOT, cfg["figures_dir"])

    # Load
    df = pd.read_csv(raw_path)

    # Clean
    df_clean = clean_dataset(df)
    os.makedirs(os.path.dirname(out_processed), exist_ok=True)
    df_clean.to_csv(out_processed, index=False)

    # EDA
    overall = churn_rate(df_clean)
    by_contract = churn_by_category(df_clean, "Contract")
    by_payment = churn_by_category(df_clean, "PaymentMethod")
    corr = basic_correlations(df_clean)

    # Save metrics
    with open(os.path.join(figdir, "churn_rate_overall.txt"), "w") as f:
        f.write(f"Overall churn rate: {overall:.3f}\n")

    by_contract.to_csv(os.path.join(figdir, "churn_by_contract.csv"))
    by_payment.to_csv(os.path.join(figdir, "churn_by_payment.csv"))
    corr.to_csv(os.path.join(figdir, "correlation_with_churn_numeric.csv"))

    # Visuals
    plot_churn_by_contract(df_clean, figdir)
    plot_monthly_charges_hist(df_clean, figdir)
    plot_tenure_vs_monthly(df_clean, figdir)

    print("Analysis complete.")
    print(f"Cleaned data: {out_processed}")
    print(f"Figures and metrics saved to: {figdir}")

if __name__ == "__main__":
    main()
