
# AI-Powered Student Performance Prediction System

## Project Overview
This project uses Machine Learning to predict student academic
performance based on study habits, attendance, previous scores,
and other educational factors.

The system predicts:
- Good Performance
- Average Performance
- Needs Improvement

It also provides prediction confidence and rule-based improvement
suggestions through a command-line interface.

## Technologies Used
- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Joblib
- Google Colab

## Dataset
StudentPerformanceFactors.csv

The dataset contains student-related factors such as:
- Hours Studied
- Attendance
- Previous Scores
- Sleep Hours
- Motivation Level
- Parental Involvement
- Access to Resources

## Machine Learning Algorithms
1. Logistic Regression
2. Decision Tree
3. Random Forest

## Best Model
Logistic Regression

Selected based on Cross-Validation Macro F1-Score.

## Features
- Data preprocessing
- Exploratory Data Analysis
- Missing value handling
- Feature encoding and scaling
- Machine Learning model training
- Model evaluation
- Feature importance analysis
- Command-line prediction
- Rule-based improvement suggestions

## Project Structure

AI-Student-Performance-Prediction/
|
|-- dataset/
|   |-- StudentPerformanceFactors.csv
|
|-- models/
|   |-- student_performance_model.pkl
|
|-- reports/
|   |-- model_comparison.csv
|   |-- feature_importance.csv
|   |-- model_evaluation_report.txt
|
|-- main.py
|-- requirements.txt
|-- README.md

## How to Run

1. Install Python.
2. Install dependencies:
   pip install -r requirements.txt
3. Run:
   python main.py

## Limitations
- Dataset classes are highly imbalanced.
- Predictions are estimates and not guaranteed outcomes.
- Feature importance does not establish causation.
- Suggestions are rule-based.

## Future Enhancements
- Improve minority-class prediction.
- Add more student-related features.
- Improve prediction calibration.
- Deploy on a suitable interface if project requirements allow.

## Conclusion
The project demonstrates the use of Machine Learning to predict
student performance and provide academic improvement guidance.
