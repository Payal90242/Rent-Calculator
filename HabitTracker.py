import os
import pandas as pd
import streamlit as st

# 1. File aur exact column names define karein
FILE_NAME = "health_tracker.csv"
COLUMNS = ["Date", "Sleep_Hours", "Workout_Mins", "Water_Liters", "Mood_Score"]

# 2. Existing data load karein ya naya DataFrame banayein
if os.path.exists(FILE_NAME):
    df = pd.read_csv(FILE_NAME)
else:
    df = pd.DataFrame(columns=COLUMNS)

st.title("Daily Health Tracker")

# 3. Form inputs
with st.form("health_form"):
    entry_date = st.date_input("Date")
    sleep = st.number_input("Sleep (Hours)", min_value=0.0, max_value=24.0, step=0.5)
    workout = st.number_input("Workout (Minutes)", min_value=0, max_value=300, step=5)
    water = st.number_input("Water (Liters)", min_value=0.0, max_value=15.0, step=0.5)
    mood = st.slider("Mood Score (1-10)", 1, 10, 5)
    submitted = st.form_submit_button("Save")

# 4. Data save karne ka sahi tarika (exact columns ke sath)
if submitted:
    new_data = pd.DataFrame(
        [[str(entry_date), sleep, workout, water, mood]],
        columns=COLUMNS
    )
    df = pd.concat([df, new_data], ignore_index=True)
    df.to_csv(FILE_NAME, index=False)
    st.success("Data saved successfully!")

# 5. Data aur chart dikhayein (ab 'Sleep_Hours' error nahi aayega)
if not df.empty:
    st.dataframe(df)
    st.line_chart(df.set_index("Date")[["Sleep_Hours"]])