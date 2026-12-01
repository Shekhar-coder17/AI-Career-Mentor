from ai.career_predictor import predict_career


# Sample student skills
student_skills = [
    "python",
    "sql",
    "machine_learning",
    "data_analysis",
    "problem_solving"
]


career, recommendations = predict_career(student_skills)


print("\n===== AI CAREER PREDICTION =====")

print("Recommended Career:", career)

print("\nOther Career Recommendations:")

for name, score in recommendations[:5]:
    print(f"{name}: {score}%")