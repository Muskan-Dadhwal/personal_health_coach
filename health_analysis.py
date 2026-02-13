import pandas as pd
import matplotlib.pyplot as plt

# Load data
data = pd.read_csv("health_data.csv")

print("\n===== HEALTH DATA =====")
print(data)

# Create record index for better x-axis
record_numbers = range(1, len(data) + 1)

# -----------------------
# 1️⃣ BMI Trend
# -----------------------
plt.figure()
plt.plot(record_numbers, data["BMI"])
plt.title("BMI Trend")
plt.xlabel("Record Number")
plt.ylabel("BMI")
plt.xticks(record_numbers)
plt.show()

# -----------------------
# 2️⃣ Weight Trend
# -----------------------
plt.figure()
plt.plot(record_numbers, data["Weight"])
plt.title("Weight Trend")
plt.xlabel("Record Number")
plt.ylabel("Weight (kg)")
plt.xticks(record_numbers)
plt.show()

# -----------------------
# 3️⃣ Calories Trend
# -----------------------
plt.figure()
plt.plot(record_numbers, data["Calories"])
plt.title("Daily Calories Trend")
plt.xlabel("Record Number")
plt.ylabel("Calories")
plt.xticks(record_numbers)
plt.show()

# -----------------------
# 4️⃣ Category Distribution
# -----------------------
plt.figure()
data["Category"].value_counts().plot(kind="bar")
plt.title("BMI Category Distribution")
plt.xlabel("Category")
plt.ylabel("Count")
plt.show()

# -----------------------
# 5️⃣ Progress Tracking
# -----------------------
if len(data) > 1:
    first_bmi = data["BMI"].iloc[0]
    latest_bmi = data["BMI"].iloc[-1]

    print("\n===== PROGRESS REPORT =====")
    print("First BMI:", first_bmi)
    print("Latest BMI:", latest_bmi)

    if latest_bmi < first_bmi:
        print("Great job! Your BMI has improved 📉")
    elif latest_bmi > first_bmi:
        print("Your BMI has increased. Try improving your routine.")
    else:
        print("Your BMI is stable.")
else:
    print("\nNot enough data for progress tracking.")

# -----------------------
# 6️⃣ Statistical Summary
# -----------------------
print("\n===== STATISTICAL SUMMARY =====")

print("Average BMI:", round(data["BMI"].mean(), 2))
print("Maximum BMI:", data["BMI"].max())
print("Minimum BMI:", data["BMI"].min())

print("Average Weight:", round(data["Weight"].mean(), 2))
print("Average Calories:", round(data["Calories"].mean(), 2))
