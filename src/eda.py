
"""
EDA utilities for Telco churn dataset.
(No inferential statistics required.)
"""
from typing import Dict
import pandas as pd

def churn_rate(df: pd.DataFrame) -> float:
    """Compute overall churn rate (share of 'Yes' in Churn)."""
    return (df["Churn"] == "Yes").mean()

def churn_by_category(df: pd.DataFrame, col: str) -> pd.Series:
    """Compute churn rate grouped by a categorical column."""
    return df.groupby(col)["Churn"].apply(lambda s: (s=="Yes").mean()).sort_values(ascending=False)

def basic_correlations(df: pd.DataFrame) -> pd.Series:
    """Correlations of numeric features with churn (encoded 1 for Yes, 0 for No)."""
    df_num = df.select_dtypes(include="number").copy()
    df_num["Churn_num"] = (df["Churn"]=="Yes").astype(int)
    corr = df_num.corr(numeric_only=True)["Churn_num"].drop("Churn_num")
    return corr.sort_values(ascending=False)
