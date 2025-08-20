import pandas as pd

def basic_clean(df):
    for c in df.select_dtypes(include='object').columns:
        df[c]=df[c].astype(str).str.strip()
    return df
