import pandas as pd
import joblib
import os
from data_loader import load_clean_data
from config import DATA_FILE, MODEL_FILE

# Load the cleaned dataset
df = load_clean_data(DATA_FILE)

# Drop target column to make predictions
X = df.drop(columns=["Level"], errors='ignore')

# Load the trained model
if not os.path.exists(MODEL_FILE):
    raise FileNotFoundError(f"❌ Model not found at: {MODEL_FILE}")

model = joblib.load(MODEL_FILE)

# Make predictions
predictions = model.predict(X)

# Append predictions to the DataFrame
df["Predicted_Level"] = predictions

# Show predictions
print("🔍 Sample Predictions:")
print(df[["Predicted_Level"]].head())

# Save predictions to a new CSV
df.to_csv("predicted_results.csv", index=False)
print("✅ Predictions saved to 'predicted_results.csv'")
