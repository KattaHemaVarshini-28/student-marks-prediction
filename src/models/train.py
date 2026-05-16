import joblib
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from src.data.preprocess import load_and_preprocess

# Load data
X, y = load_and_preprocess("data/raw/student_data.csv")

# Split data
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Create model
model = LinearRegression()

# Train model
model.fit(X_train, y_train)

# Save model
joblib.dump(model, "models/trained_model.pkl")

print("Model trained and saved successfully")