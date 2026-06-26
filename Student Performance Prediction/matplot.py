import matplotlib.pyplot as plt
import pandas as pd
df = pd.read_csv("student.csv")
plt.hist(df["Attendance"])
plt.title("Attendance Distribution")
plt.xlabel("Attendance")
plt.ylabel("Students")
plt.show()