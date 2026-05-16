from src.data.preprocess import load_and_preprocess

X, y = load_and_preprocess("data/raw/student_data.csv")

print("\nFeatures:\n", X.head())
print("\nTarget:\n", y.head())