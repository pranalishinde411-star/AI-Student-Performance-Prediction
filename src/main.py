
import os
import joblib
import pandas as pd

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

MODEL_PATH = os.path.join(
    BASE_DIR, "models", "student_performance_model.pkl"
)

DATASET_PATH = os.path.join(
    BASE_DIR, "dataset", "StudentPerformanceFactors.csv"
)

model = joblib.load(MODEL_PATH)
df = pd.read_csv(DATASET_PATH)

feature_columns = df.drop(
    columns=["Exam_Score", "Performance_Category"],
    errors="ignore"
).columns.tolist()


def get_student_input():
    student_data = {}

    print("\n========== STUDENT DETAILS ==========\n")

    for column in feature_columns:

        if pd.api.types.is_numeric_dtype(df[column]):
            while True:
                try:
                    value = float(input(f"Enter {column}: "))
                    student_data[column] = value
                    break
                except ValueError:
                    print("Please enter a valid number.")

        else:
            categories = df[column].dropna().unique().tolist()

            print(f"\nSelect {column}:")
            for i, category in enumerate(categories, start=1):
                print(f"{i}. {category}")

            while True:
                try:
                    choice = int(input("Enter choice number: "))

                    if 1 <= choice <= len(categories):
                        student_data[column] = categories[choice - 1]
                        break
                    else:
                        print("Invalid choice. Try again.")

                except ValueError:
                    print("Please enter a valid number.")

    return pd.DataFrame([student_data])


def generate_suggestions(student):
    suggestions = []

    if student["Attendance"] < 75:
        suggestions.append(
            "Improve attendance and attend classes regularly."
        )

    if student["Hours_Studied"] < 2:
        suggestions.append(
            "Increase study time with a consistent schedule."
        )

    if student["Previous_Scores"] < 60:
        suggestions.append(
            "Revise previous topics and practice more questions."
        )

    if student["Tutoring_Sessions"] < 1:
        suggestions.append(
            "Consider additional tutoring or academic guidance."
        )

    if student["Sleep_Hours"] < 7:
        suggestions.append(
            "Maintain a healthy sleep schedule."
        )

    if not suggestions:
        suggestions.append(
            "Maintain your current learning habits and continue practicing."
        )

    return suggestions


def predict_student_performance():
    student = get_student_input()

    prediction = model.predict(student)[0]

    print("\n========== PREDICTION RESULT ==========")
    print("Predicted Performance:", prediction)

    if hasattr(model, "predict_proba"):
        probabilities = model.predict_proba(student)[0]
        classes = model.named_steps["classifier"].classes_

        print("\nPrediction probabilities:")
        for category, probability in zip(classes, probabilities):
            print(f"{category}: {probability * 100:.2f}%")

        confidence = max(probabilities) * 100
        print(f"\nPrediction Confidence: {confidence:.2f}%")

    print("\n========== IMPROVEMENT SUGGESTIONS ==========")

    student_record = student.iloc[0]
    suggestions = generate_suggestions(student_record)

    for i, suggestion in enumerate(suggestions, start=1):
        print(f"{i}. {suggestion}")

    print("\n============================================")


if __name__ == "__main__":
    predict_student_performance()
