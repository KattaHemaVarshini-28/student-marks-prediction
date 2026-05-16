from sklearn.metrics import mean_absolute_error, r2_score
from sklearn.model_selection import train_test_split
import joblib

from src.data.preprocess import load_and_preprocess

# Load data
X, y = load_and_preprocess("data/raw/student_data.csv")

# Split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Load model
model = joblib.load("models/trained_model.pkl")

# Predict
preds = model.predict(X_test)

# Metrics
mae = mean_absolute_error(y_test, preds)
r2 = r2_score(y_test, preds)

print("\nMAE:", mae)
print("R2 Score:", r2)