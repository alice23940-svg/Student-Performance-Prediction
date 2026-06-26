import matplotlib.pyplot as plt
import pandas as pd
df = pd.read_csv("student.csv")
plt.scatter(df["StudyHours"], df["PreviousMarks"])
plt.title("Study Hours vs Previous Marks")
plt.xlabel("Study Hours")
plt.ylabel("Previous Marks")
plt.show()
