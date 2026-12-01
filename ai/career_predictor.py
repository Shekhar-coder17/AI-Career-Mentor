import joblib
import pandas as pd

MODEL_PATH = "career_model.pkl"

# Load trained model
model = joblib.load(MODEL_PATH)


def predict_career(student_skills):

    features = [
        "python",
        "sql",
        "machine_learning",
        "data_analysis",
        "html",
        "css",
        "javascript",
        "java",
        "cybersecurity",
        "cloud",
        "communication",
        "problem_solving"
    ]

    # Create input dictionary
    input_data = {}

    for feature in features:
        input_data[feature] = 1 if feature in student_skills else 0

    # Convert into DataFrame
    input_df = pd.DataFrame([input_data])

    # Predict career
    prediction = model.predict(input_df)[0]

    # Get probabilities
    probabilities = model.predict_proba(input_df)[0]

    career_scores = {}

    for career, score in zip(model.classes_, probabilities):
        career_scores[career] = round(float(score) * 100, 2)

    # Sort careers by score
    sorted_careers = sorted(
        career_scores.items(),
        key=lambda x: x[1],
        reverse=True
    )

    return prediction, sorted_careers