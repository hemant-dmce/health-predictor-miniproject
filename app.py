# ==============================
# IMPORT LIBRARIES
# ==============================
import streamlit as st
import pandas as pd
import pickle

# ==============================
# LOAD TRAINED MODEL
# ==============================
# Load the saved ML models (dictionary of models)
models = pickle.load(open("model.pkl", "rb"))

# ==============================
# PAGE CONFIGURATION
# ==============================
st.set_page_config(page_title="Health Predictor", layout="centered")

# ==============================
# CUSTOM CSS (MODERN UI)
# ==============================
st.markdown("""
<style>
.main {
	background-color: #0e1117;
}
h1 {
	text-align: center;
	color: #00C9A7;
}
.stButton>button {
	background-color: #00C9A7;
	color: black;
	font-size: 16px;
	border-radius: 10px;
	padding: 10px;
}
.result-box {
	padding: 15px;
	border-radius: 10px;
	margin: 10px 0;
	font-size: 18px;
}
.low {
	background-color: #1f3d2b;
	color: #00ff9c;
}
.high {
	background-color: #3d1f1f;
	color: #ff4b4b;
}
</style>
""", unsafe_allow_html=True)

# ==============================
# TITLE SECTION
# ==============================
st.markdown("<h1>AI Lifestyle Disease Predictor</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align:center;'>Predict Diabetes, BP, Heart Disease & Obesity</p>", unsafe_allow_html=True)

st.markdown("---")

# ==============================
# INPUT SECTION
# ==============================
st.subheader("Enter Your Lifestyle Details")

# Create 2 columns for better layout
col1, col2 = st.columns(2)

with col1:
	age = st.slider("Age", 0, 100, 25)
	bmi = st.slider("BMI", 15.0, 40.0, 25.0)
	sleep = st.slider("Sleep Hours", 3, 10, 6)

with col2:
	exercise = st.slider("Exercise (hrs/day)", 0.0, 3.0, 0.5)
	stress = st.slider("Stress Level (1-10)", 1, 10, 5)
	screen = st.slider("Screen Time (hrs/day)", 1, 15, 5)

# Dropdown inputs
junk = st.selectbox("Junk Food Intake", ["Low", "Medium", "High"])
family = st.selectbox("Family History", ["No", "Yes"])
gender = st.selectbox("Gender", ["Female", "Male"])

# ==============================
# DATA PREPROCESSING
# ==============================
# Convert categorical inputs into numerical values
junk_map = {"Low":0, "Medium":1, "High":2}
family_map = {"No":0, "Yes":1}
gender_map = {"Female":0, "Male":1}

# Create DataFrame (same format as training data)
input_data = pd.DataFrame([{
	'Age': age,
	'Gender': gender_map[gender],
	'BMI': bmi,
	'Sleep_Hours': sleep,
	'Exercise_Hours': exercise,
	'Junk_Food_Intake': junk_map[junk],
	'Stress_Level': stress,
	'Screen_Time': screen,
	'Family_History': family_map[family]
}])

# ==============================
# PREDICTION FUNCTION (REAL ML)
# ==============================
def predict(data):
	results = {}

	# Loop through each disease model
	for disease in models:
		prediction = models[disease].predict(data)

		# Convert 0/1 → NO/YES
		results[disease] = "YES" if prediction[0] == 1 else "NO"

	return results

# ==============================
# PREDICT BUTTON
# ==============================
if st.button("Predict"):
	results = predict(input_data)

	st.markdown("## Results")

	# Display results with styled boxes
	for disease, result in results.items():
		if result == "YES":
			st.markdown(f"<div class='result-box high'>{disease}: HIGH RISK ⚠️</div>", unsafe_allow_html=True)
		else:
			st.markdown(f"<div class='result-box low'>{disease}: LOW RISK ✅</div>", unsafe_allow_html=True)