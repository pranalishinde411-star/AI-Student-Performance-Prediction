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

The dataset contains 6,607 student records and 20 columns,
including student-related factors such as:
- Hours Studied
- Attendance
- Previous Scores
- Sleep Hours
- Motivation Level
- Parental Involvement
- Access to Resources
- Tutoring Sessions
- Teacher Quality

## Machine Learning Algorithms
1. Logistic Regression
2. Decision Tree
3. Random Forest

## Best Model
Logistic Regression

Selected based on the highest Cross-Validation Macro F1-Score.

## Features
- Data preprocessing
- Exploratory Data Analysis (EDA)
- Missing value handling
- Duplicate record removal
- Feature encoding and scaling
- Machine Learning model training
- Model comparison and evaluation
- Confusion matrix analysis
- Feature importance analysis
- Command-line prediction
- Prediction confidence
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
|-- src/
|   |-- main.py
|
|-- requirements.txt
|-- README.md

## Model Evaluation

| Model | Accuracy | Cross-Validation Macro F1 |
|---|---:|---:|
| Logistic Regression | 76.25% | 0.5571 |
| Decision Tree | 88.96% | 0.4744 |
| Random Forest | 97.05% | 0.3284 |

Logistic Regression was selected because it achieved the highest
Cross-Validation Macro F1-Score.

The dataset has significant class imbalance, so accuracy alone
is not sufficient to evaluate model performance.

## How to Run

1. Install Python.
2. Clone the repository.
3. Navigate to the project directory.
4. Install dependencies:

   pip install -r requirements.txt

5. Run the command-line application:

   python src/main.py

## Limitations
- Dataset classes are highly imbalanced.
- Predictions are estimates and not guaranteed outcomes.
- Feature importance does not establish causation.
- Suggestions are rule-based.
- Further testing on independent student datasets is necessary.

## Future Enhancements
- Improve minority-class prediction.
- Add more student-related features.
- Apply hyperparameter optimization.
- Improve prediction probability calibration.
- Explore explainable AI techniques.
- Deploy on a suitable interface if project requirements allow.

## Conclusion
The project demonstrates the use of Machine Learning to predict
student performance and provide academic improvement guidance.

It highlights how data-driven techniques can help identify
students who may benefit from additional academic support.
