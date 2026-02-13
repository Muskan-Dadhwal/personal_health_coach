import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="Personal Health Coach", layout="wide")

st.title("🏥 Personal Health Coach Dashboard")

# Load Data
try:
    data = pd.read_csv("health_data.csv")
except FileNotFoundError:
    st.error("No data found! Please run health_coach.py first.")
    st.stop()

st.subheader("📋 Health Data Table")
st.dataframe(data)

# Record numbers for plotting
record_numbers = range(1, len(data) + 1)

# Create two columns
col1, col2 = st.columns(2)

# -----------------------
# BMI Trend
# -----------------------
with col1:
    st.subheader("📈 BMI Trend")
    fig1 = plt.figure()
    plt.plot(record_numbers, data["BMI"])
    plt.xlabel("Record Number")
    plt.ylabel("BMI")
    st.pyplot(fig1)

# -----------------------
# Weight Trend
# -----------------------
with col2:
    st.subheader("⚖ Weight Trend")
    fig2 = plt.figure()
    plt.plot(record_numbers, data["Weight"])
    plt.xlabel("Record Number")
    plt.ylabel("Weight (kg)")
    st.pyplot(fig2)

# -----------------------
# Calories Trend
# -----------------------
st.subheader("🔥 Daily Calories Trend")
fig3 = plt.figure()
plt.plot(record_numbers, data["Calories"])
plt.xlabel("Record Number")
plt.ylabel("Calories")
st.pyplot(fig3)

# -----------------------
# Category Distribution
# -----------------------
st.subheader("📊 BMI Category Distribution")
fig4 = plt.figure()
data["Category"].value_counts().plot(kind="bar")
plt.xlabel("Category")
plt.ylabel("Count")
st.pyplot(fig4)

# -----------------------
# Progress Report
# -----------------------
st.subheader("📉 Progress Report")

if len(data) > 1:
    first_bmi = data["BMI"].iloc[0]
    latest_bmi = data["BMI"].iloc[-1]

    st.write("First BMI:", first_bmi)
    st.write("Latest BMI:", latest_bmi)

    if latest_bmi < first_bmi:
        st.success("Great job! Your BMI has improved 🎉")
    elif latest_bmi > first_bmi:
        st.warning("Your BMI has increased. Try improving your routine.")
    else:
        st.info("Your BMI is stable.")
else:
    st.info("Not enough data for progress tracking.")

# -----------------------
# Statistical Summary
# -----------------------
st.subheader("📊 Statistical Summary")

st.write("Average BMI:", round(data["BMI"].mean(), 2))
st.write("Maximum BMI:", data["BMI"].max())
st.write("Minimum BMI:", data["BMI"].min())
st.write("Average Weight:", round(data["Weight"].mean(), 2))
st.write("Average Calories:", round(data["Calories"].mean(), 2))
