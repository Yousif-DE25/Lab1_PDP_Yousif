import pandas as pd

def transform_data(df):
    # Rensa whitespace
    df["name"] = df["name"].str.strip()
    df["currency"] = df["currency"].str.strip()

    # Price till nummer
    df["price"] = pd.to_numeric(df["price"], errors="coerce")

    # Flags
    df["flag_missing_currency"] = df["currency"].isna()
    df["flag_extreme_price"] = df["price"] > 100000
    df["flag_zero_price"] = df["price"] == 0

    return df
