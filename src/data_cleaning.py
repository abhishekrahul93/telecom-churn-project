
"""
Data cleaning utilities for Telco churn dataset.
"""
from typing import Tuple
import pandas as pd

def standardize_strings(df: pd.DataFrame) -> pd.DataFrame:
    """Strip whitespace and unify Yes/No casing across object columns."""
    for col in df.select_dtypes(include="object").columns:
        df[col] = df[col].astype(str).str.strip()
        df[col] = df[col].replace({"yes":"Yes","no":"No"})
    return df

def coerce_numeric(df: pd.DataFrame) -> pd.DataFrame:
    """Coerce numeric columns where applicable (e.g., TotalCharges)."""
    for col in ["tenure", "MonthlyCharges", "TotalCharges"]:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors="coerce")
    return df

def handle_missing(df: pd.DataFrame) -> pd.DataFrame:
    """Simple missing-data strategy: drop rows missing target or id; impute numerics with median."""
    if "Churn" in df.columns:
        df = df.dropna(subset=["Churn"])
    if "customerID" in df.columns:
        df = df.dropna(subset=["customerID"])
    for col in df.select_dtypes(include="number").columns:
        df[col] = df[col].fillna(df[col].median())
    for col in df.select_dtypes(exclude="number").columns:
        df[col] = df[col].fillna(df[col].mode().iloc[0])
    return df

def drop_duplicates(df: pd.DataFrame) -> pd.DataFrame:
    """Drop duplicate customerID rows, keeping the first occurrence."""
    if "customerID" in df.columns:
        df = df.drop_duplicates(subset=["customerID"], keep="first")
    else:
        df = df.drop_duplicates()
    return df

def clean_dataset(df: pd.DataFrame) -> pd.DataFrame:
    """Run the full cleaning pipeline."""
    df = standardize_strings(df.copy())
    df = coerce_numeric(df)
    df = handle_missing(df)
    df = drop_duplicates(df)
    return df
