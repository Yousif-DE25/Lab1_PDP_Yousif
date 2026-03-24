from ingest import load_data
from transform import transform_data
import pandas as pd

df = load_data()

df_valid, df_rejected = transform_data(df)

# Analys och sammanfattning
summary = {
    "average_price": df_valid["price"].mean(),
    "median_price": df_valid["price"].median(),
    "total_products": len(df_valid),
    "missing_price_count": df["price"].isna().sum()
}

summary_df = pd.DataFrame([summary])
summary_df.to_csv("analytics_summary.csv", index=False)

# Visa några rader av både godkända och avvisade data
print("VALID:")
print(df_valid.head())

print("\nREJECTED:")
print(df_rejected.head())
