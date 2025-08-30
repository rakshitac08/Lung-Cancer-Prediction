import os
import logging
import joblib
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report

from data_loader import load_clean_data
from config import DATA_PATH, MODEL_DIR, MODEL_FILE

# Set up logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

# Load data
df = load_clean_data(DATA_PATH)
logging.info(f"✅ Data loaded from: {DATA_PATH}")

# Features and target
X = df.drop(columns=["Level"])
y = df["Level"]

# Split the data
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)
logging.info("✅ Completed train-test split")

# Train the model
model = RandomForestClassifier(random_state=42)
model.fit(X_train, y_train)
logging.info("✅ Model training completed")

# Evaluate the model
y_pred = model.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)
report = classification_report(y_test, y_pred)

logging.info(f"🔍 Accuracy on Test Data: {accuracy:.4f}")
logging.info("🔍 Classification Report:\n" + report)

# Save the model
os.makedirs(MODEL_DIR, exist_ok=True)
joblib.dump(model, MODEL_FILE)
logging.info(f"✅ Trained model saved at: {MODEL_FILE}")
