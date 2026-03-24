from ingest import load_data
from transform import transform_data
import pandas as pd

# Huvudfilen som kör hela processen: inläsning, transformation och analys.
df = load_data()

df_valid, df_rejected = transform_data(df)

# Analys och sammanfattning
summary = {
    "Snittpris": df["price"].mean(),
    "Medianpris": df["price"].median(),
    "Antal_produkter": len(df),
    "Antal_saknat_pris": df["price"].isna().sum()
}


summary_df = pd.DataFrame([summary])
summary_df.to_csv("analytics_summary.csv", index=False)

# Visa några rader av både godkända och avvisade data
print("VALID:")
print(df_valid.head())

print("\nREJECTED:")
print(df_rejected.head())
