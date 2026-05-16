import joblib
import pandas as pd

# Load model
model = joblib.load("models/trained_model.pkl")

# Create sample input
sample = pd.DataFrame([{
    "number_courses": 5,
    "time_study": 6.5
}])

# Predict
prediction = model.predict(sample)

print("\nPredicted Marks:", prediction[0])
