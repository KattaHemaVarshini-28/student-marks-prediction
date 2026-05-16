import pandas as pd

def load_and_preprocess(path):
    df = pd.read_csv(path)

    print("\nRaw Data:\n", df.head())

    df = df.dropna()

    X = df.drop("Marks", axis=1)
    y = df["Marks"]

    return X, y