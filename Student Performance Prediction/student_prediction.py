import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score

# Load dataset
df = pd.read_csv("student.csv")

# Input and Output
X = df[['StudyHours', 'Attendance', 'PreviousMarks']]
y = df['Pass']

# Split data
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Train model
model = DecisionTreeClassifier()
model.fit(X_train, y_train)

# Prediction
y_pred = model.predict(X_test)

# Accuracy
print("Accuracy:", accuracy_score(y_test, y_pred))

# New student prediction
new_student = [[5, 90, 70]]
result = model.predict(new_student)

if result[0] == 1:
    print("Prediction: Pass")
else:
    print("Prediction: Fail")