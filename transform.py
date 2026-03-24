import pandas as pd

# Transformationsfunktion som tar en DataFrame och returnerar två DataFrames
def transform_data(df):
    df["name"] = df["name"].str.strip()
    df["currency"] = df["currency"].str.strip()

    df["price"] = pd.to_numeric(df["price"], errors="coerce")

    # Skapa flaggor för avvikande värden
    df["flag_missing_currency"] = df["currency"].isna()
    df["flag_extreme_price"] = df["price"] > 100000
    df["flag_zero_price"] = df["price"] == 0

    # Avvisade värden: pris saknas, pris är negativt, valuta saknas
    reject_condition = (
        (df["price"].isna()) |
        (df["price"] < 0) |
        (df["currency"].isna())
    )
    # Dela upp i godkända och avvisade data
    df_rejected = df[reject_condition].copy()
    df_valid = df[~reject_condition].copy()

    return df_valid, df_rejected
