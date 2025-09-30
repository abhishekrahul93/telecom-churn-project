
# Telecom Customer Churn — Mini Project

An end-to-end, lightweight project aligned to an adaptable rubric. Focuses on:
- Problem definition → churn reduction
- Data cleaning & wrangling
- EDA & visuals (no dashboard required)
- Insights & actionable recommendations
- Clean structure & documentation

> **Notes for evaluators/students:** Advanced inferential statistics and dashboards are **not required**. Apply only criteria relevant to your project context.

## 🧩 Business Problem
Customer churn directly impacts recurring revenue for a telecom. We analyze which factors are associated with churn and produce actionable recommendations to reduce it.

**Key questions**
1. Which customer attributes and behaviors are most associated with churn?
2. What segments are at highest risk?
3. What interventions could reduce churn?

## 📦 Repository Structure
```
.
├── config/
│   └── config.yaml
├── data/
│   ├── raw/
│   │   └── SAMPLE_telco_churn.csv
│   └── processed/
├── notebooks/
├── reports/
│   └── figures/
├── src/
│   ├── data_cleaning.py
│   ├── eda.py
│   ├── visualization.py
│   └── run_analysis.py
├── requirements.txt
└── README.md
```

## 🚀 Quickstart
```bash
# 1) Create and activate a virtual environment (optional but recommended)
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

# 2) Install dependencies
pip install -r requirements.txt

# 3) Run the pipeline (uses the sample dataset and saves figures)
python src/run_analysis.py
```

Figures are written to `reports/figures/` and a cleaned CSV to `data/processed/`.

## 🔄 Swap in the full dataset (optional)
Replace `data/raw/SAMPLE_telco_churn.csv` with the full Kaggle Telco Churn dataset named the **same**, or update `config/config.yaml` with your actual file path.

## 📊 Outputs (sample)
- `churn_rate_overall.txt`
- `churn_by_contract.png`
- `monthly_charges_hist.png`
- `tenure_vs_monthly_scatter.png`

## 🧹 Data Cleaning (implemented)
- Trim/standardize string categories
- Coerce numeric types (e.g., `TotalCharges`)
- Handle missing values (simple strategy)
- Remove duplicates by `customerID`
- Save processed CSV

## 🔎 EDA (implemented)
- Overall churn rate
- Churn by contract type, payment method
- Distributions: monthly charges, tenure
- Simple correlations (numeric only)

## 🧭 Insights (from the sample)
- Month-to-month contracts are associated with higher churn
- Higher monthly charges correlate with churn
- Electronic check users show elevated churn (in many telco datasets)
- Recommend: promote annual contracts, incentivize auto-pay/credit card, and create better-value tiers

## 🧪 Scope & Rubric Fit
- No inferential statistics required
- Dashboard not mandatory
- Clean, modular code with docstrings
- README as central documentation
- Presentation outline: Problem → Data → Cleaning → EDA → Insights → Actions → Next steps

## 🧑‍🤝‍🧑 Collaborating
Your teammate can **fork** this repo on GitHub and open PRs. Suggested branches: `feature/eda`, `feature/cleaning`, `docs/presentation`.

## 📝 License
MIT — feel free to use, fork, and adapt.
