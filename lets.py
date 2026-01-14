import pandas as pd
import numpy as np
import plotly.express as px
from sklearn.linear_model import LinearRegression
import streamlit as st

# -----------------------------
# PAGE CONFIG
# -----------------------------
st.set_page_config(page_title="Smart Health Dashboard", layout="wide")
st.title("📊 Smart Health Management Platform")

# -----------------------------
# USER PROFILE INPUTS
# -----------------------------
st.sidebar.header("👤 User Profile")

name = st.sidebar.text_input("Name")
age = st.sidebar.number_input("Age", min_value=1, max_value=120, value=25)
gender = st.sidebar.selectbox("Gender", ["Male", "Female"])
height = st.sidebar.number_input("Height (cm)", min_value=50.0, value=170.0, step=0.5)
weight = st.sidebar.number_input("Weight (kg)", min_value=1.0, value=60.0, step=0.5)
diet = st.sidebar.selectbox("Diet Preference", ["Veg", "Non-Veg", "Vegan"])
budget = st.sidebar.number_input("Budget (₹)", min_value=0.0, value=20000.0, step=500.0)

run_dashboard = st.sidebar.button("🚀 Load Dashboard")

if not run_dashboard:
    st.info("👈 Enter your details from the sidebar and click **Load Dashboard**")
    st.stop()

# -----------------------------
# BMI CALCULATION
# -----------------------------
height_m = height / 100
bmi = weight / (height_m ** 2)

if bmi < 18.5:
    bmi_status = "Underweight"
elif bmi < 25:
    bmi_status = "Normal"
elif bmi < 30:
    bmi_status = "Overweight"
else:
    bmi_status = "Obese"

# -----------------------------
# BMR & CALORIES
# -----------------------------
if gender == "Male":
    bmr = 10 * weight + 6.25 * height - 5 * age + 5
else:
    bmr = 10 * weight + 6.25 * height - 5 * age - 161

tdee = int(bmr * 1.2)

# -----------------------------
# MACROS
# -----------------------------
protein_g = (tdee * 0.25) / 4
carb_g = (tdee * 0.50) / 4
fat_g = (tdee * 0.25) / 9
vitamin_g = 15

nutrition_df = pd.DataFrame({
    "Nutrient": ["Protein", "Carbohydrates", "Fats", "Vitamins & Minerals"],
    "Grams per day": [protein_g, carb_g, fat_g, vitamin_g]
})

# -----------------------------
# DIET RECOMMENDATION
# -----------------------------
diet_tips = {
    "Veg": "🥗 Lentils, paneer, vegetables, fruits, dairy, whole grains",
    "Non-Veg": "🍗 Eggs, fish, chicken breast, vegetables, fruits",
    "Vegan": "🌱 Tofu, soy, beans, quinoa, nuts, seeds, B12 supplements"
}
diet_tip = diet_tips[diet]

# -----------------------------
# MEAL PLAN GENERATOR
# -----------------------------
meal_plans = {
    "Veg": ["Oats & fruits", "Dal + rice + salad", "Paneer & roti", "Nuts & yogurt"],
    "Non-Veg": ["Egg omelette + toast", "Chicken + rice", "Fish + veggies", "Fruit bowl"],
    "Vegan": ["Smoothie bowl", "Chickpea salad", "Tofu stir fry", "Nuts & seeds"]
}

meal_plan = meal_plans[diet]

# -----------------------------
# WORKOUT RECOMMENDATIONS
# -----------------------------
if bmi_status == "Underweight":
    workout = ["Light strength training", "Yoga", "Resistance bands", "Walking"]
elif bmi_status == "Normal":
    workout = ["Jogging", "Strength training", "Cycling", "Yoga"]
elif bmi_status == "Overweight":
    workout = ["Brisk walking", "Cardio", "Bodyweight exercises", "Swimming"]
else:
    workout = ["Low impact cardio", "Walking", "Chair exercises", "Stretching"]

# -----------------------------
# BUDGET HEALTH SCORE (Static sample)
# -----------------------------
avg_monthly_expense = 20000
ratio = avg_monthly_expense / budget if budget > 0 else 1

if ratio <= 0.8:
    budget_score, budget_status = 90, "🟢 Excellent"
elif ratio <= 1:
    budget_score, budget_status = 70, "🟡 Good"
elif ratio <= 1.2:
    budget_score, budget_status = 40, "🟠 Risky"
else:
    budget_score, budget_status = 20, "🔴 Poor"

# -----------------------------
# DASHBOARD DISPLAY
# -----------------------------
st.subheader("👤 User Information")

colA, colB, colC = st.columns(3)
colA.write(f"**Name:** {name}")
colB.write(f"**Age:** {age}")
colC.write(f"**Gender:** {gender}")
colA.write(f"**Height:** {height} cm")
colB.write(f"**Weight:** {weight} kg")
colC.write(f"**Diet:** {diet}")

st.markdown("---")

# -----------------------------
# HEALTH OVERVIEW
# -----------------------------
st.subheader("🧮 Health Overview")

h1, h2, h3 = st.columns(3)
h1.metric("BMI", f"{bmi:.2f}")
h2.metric("BMI Status", bmi_status)
h3.metric("Budget Health Score", f"{budget_score}/100")

st.info(f"🍽️ Diet Recommendation: {diet_tip}")
st.info(f"💰 Budget Status: {budget_status}")

# -----------------------------
# CALORIE PROGRESS BAR
# -----------------------------
st.subheader("🔥 Daily Calories Target")

progress = min(tdee / 3000, 1.0)
st.progress(progress)
st.write(f"Target Calories: **{tdee} kcal/day**")

# -----------------------------
# NUTRITION PIE CHART
# -----------------------------
st.subheader("🥗 Daily Nutrition Requirement Distribution")

fig_nutrition = px.pie(
    nutrition_df,
    names="Nutrient",
    values="Grams per day",
    hole=0.4,
    title="Daily Macro & Micro Nutrients (grams)"
)

st.plotly_chart(fig_nutrition, use_container_width=True)
st.dataframe(nutrition_df.round(2))

# -----------------------------
# MEAL PLAN
# -----------------------------
st.subheader("🍽️ Personalized Meal Plan")

for i, meal in enumerate(meal_plan, 1):
    st.write(f"{i}. {meal}")

# -----------------------------
# WORKOUT PLAN
# -----------------------------
st.subheader("🏋️ Workout Recommendations")

for w in workout:
    st.write(f"• {w}")

st.success("✅ Dashboard updated successfully!")



