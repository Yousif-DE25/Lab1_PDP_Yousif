import pandas as pd

def load_data():
    df = pd.read_csv("lab 1 - csv.csv", sep=";")
    return df
