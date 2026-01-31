import pandas as pd
import numpy as np

def analyze_csv(df: pd.DataFrame)-> dict:

    if df.empty:
        return {
            "missing_values": {},
            "duplicate_rows": 0,
            "anomalies": []
        }


    missing = (df.isna().mean() * 100).round(2).to_dict()


    duplicate_count = int(df.duplicated().sum())

    numeric_cols = df.select_dtypes(include="number").columns
    anomalies = []

    for col in numeric_cols:
        if df[col].std() == 0:  
            continue

        z_scores = (df[col] - df[col].mean()) / df[col].std()
        anomaly_rows = df[abs(z_scores) > 3].head(20)

        anomalies = anomaly_rows.to_dict(orient="records")

    return {
        "missing_values": missing,
        "duplicate_rows": duplicate_count,
        "anomalies": anomalies
    }
