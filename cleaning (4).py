
import pandas as pd
import numpy as np

def clean_data(df):
    df = df.copy()
    df = df.drop_duplicates()

    checks = {
        'age': (15, 22),
        'G1': (0, 20),
        'G2': (0, 20),
        'G3': (0, 20),
        'Medu': (0, 4),
        'Fedu': (0, 4)
    }

    for col, (low, high) in checks.items():
        df.loc[~df[col].between(low, high), col] = np.nan

    numeric_cols = df.select_dtypes(include=np.number).columns
    for col in numeric_cols:
        df[col] = df[col].fillna(df[col].median())

    categorical_cols = df.select_dtypes(include='object').columns
    for col in categorical_cols:
        if df[col].notna().any():
            df[col] = df[col].fillna(df[col].mode()[0])

    return df
