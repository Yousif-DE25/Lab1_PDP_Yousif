import pandas as pd

# Denna fil innehåller en funktion som laddar in data från en CSV-fil och returnerar den som en DataFrame.
def load_data():
    df = pd.read_csv("lab 1 - csv.csv", sep=";")
    return df
