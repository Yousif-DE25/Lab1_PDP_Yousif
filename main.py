from ingest import load_data
from transform import transform_data

df = load_data()
df = transform_data(df)

print(df.head())
print(df.columns)
