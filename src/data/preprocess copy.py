import pandas as pd

def load_and_preprocess(path):
    df = pd.read_csv(path)

    print("Raw Data:\n", df.head())

    df = df.dropna()

    X = df.drop("marks", axis=1)
    y = df["marks"]

    return X, y