import pandas as pd
import os
import joblib

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report


# Dataset location
DATASET_PATH = "dataset/career_dataset.csv"

# Model save location
MODEL_PATH = "career_model.pkl"


# Load dataset
data = pd.read_csv(DATASET_PATH)

print("Dataset Loaded Successfully!")
print(data.head())


# Features and target
X = data.drop("career", axis=1)
y = data["career"]


# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.25,
    random_state=42
)


# Create Machine Learning Model
model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)


# Train model
model.fit(X_train, y_train)


# Prediction
predictions = model.predict(X_test)


# Model evaluation
accuracy = accuracy_score(y_test, predictions)

print("\nModel Training Completed!")
print("Accuracy:", accuracy)

print("\nClassification Report:")
print(classification_report(
    y_test,
    predictions,
    zero_division=0
))


# Save model
joblib.dump(model, MODEL_PATH)

print("\nModel saved successfully!")
print("File:", MODEL_PATH)