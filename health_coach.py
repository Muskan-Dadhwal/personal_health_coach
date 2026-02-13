import csv
import os

def calculate_bmi(weight, height):
    bmi = weight / (height ** 2)
    return round(bmi, 2)

def health_advice(bmi):
    if bmi < 18.5:
        category = "Underweight"
        advice = "Increase calorie intake and strength training."
    elif 18.5 <= bmi < 24.9:
        category = "Normal weight"
        advice = "Maintain balanced diet and exercise."
    elif 25 <= bmi < 29.9:
        category = "Overweight"
        advice = "Reduce sugar and do cardio."
    else:
        category = "Obese"
        advice = "Consult doctor and follow structured plan."
    
    return category, advice

def calorie_needs(weight):
    return weight * 30

def goal_plan(goal):
    if goal == "weight_loss":
        return "Cardio + Calorie deficit diet"
    elif goal == "muscle_gain":
        return "Weight training + High protein diet"
    elif goal == "maintain":
        return "Balanced diet + Moderate exercise"
    else:
        return "Invalid goal"

# ===== USER INPUT =====
print("===== PERSONAL HEALTH COACH =====")

name = input("Enter your name: ")
weight = float(input("Enter your weight (kg): "))
height = float(input("Enter your height (m): "))

bmi = calculate_bmi(weight, height)
category, advice = health_advice(bmi)
calories = calorie_needs(weight)

goal = input("Enter your goal (weight_loss / muscle_gain / maintain): ")
plan = goal_plan(goal)

# ===== OUTPUT =====
print("\n===== HEALTH REPORT =====")
print("Name:", name)
print("BMI:", bmi)
print("Category:", category)
print("Advice:", advice)
print("Estimated Calories:", calories)
print("Recommended Plan:", plan)

# ===== SAVE DATA TO CSV =====
file_exists = os.path.isfile("health_data.csv")

with open("health_data.csv", "a", newline="") as file:
    writer = csv.writer(file)
    
    if not file_exists:
        writer.writerow(["Name", "Weight", "Height", "BMI", "Category", "Calories", "Goal"])
    
    writer.writerow([name, weight, height, bmi, category, calories, goal])

print("\n✅ Data saved successfully to health_data.csv")
