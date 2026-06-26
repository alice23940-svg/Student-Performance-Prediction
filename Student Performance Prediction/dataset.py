import pandas as pd

data = {
    "StudyHours": [2,5,3,6,4,1,7,5,2,6],
    "Attendance": [60,80,70,90,85,55,95,88,65,92],
    "PreviousMarks": [45,65,50,75,68,35,85,72,48,80],
    "Pass": [0,1,0,1,1,0,1,1,0,1]
}

df = pd.DataFrame(data)

df.to_csv("student.csv", index=False)

print("student.csv created successfully!")