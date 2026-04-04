import streamlit as st
import pickle
import pandas as pd
import os

# Load model & columns (correct path)
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

model_path = os.path.join(BASE_DIR, 'models', 'accident_model.pkl')
columns_path = os.path.join(BASE_DIR, 'models', 'columns.pkl')

model = pickle.load(open(model_path, 'rb'))
columns = pickle.load(open(columns_path, 'rb'))

# UI
st.title("🚗 Road Accident Severity Prediction")

# Inputs
hour = st.slider("Hour", 0, 23)
temperature = st.number_input("Temperature(F)", value=70.0)
humidity = st.number_input("Humidity(%)", value=50.0)
pressure = st.number_input("Pressure", value=30.0)
visibility = st.number_input("Visibility", value=10.0)
wind_speed = st.number_input("Wind Speed", value=5.0)

# Button
if st.button("Predict"):

    # Create input dictionary
    input_dict = {
        'Temperature(F)': temperature,
        'Humidity(%)': humidity,
        'Pressure(in)': pressure,
        'Visibility(mi)': visibility,
        'Wind_Speed(mph)': wind_speed
    }

    # Convert to dataframe
    input_df = pd.DataFrame([input_dict])

    # Add Hour
    input_df['Hour'] = hour

    # Apply encoding
    input_df = pd.get_dummies(input_df)

    # Match training columns
    input_df = input_df.reindex(columns=columns, fill_value=0)

    # Prediction
    prediction = model.predict(input_df)
    severity = prediction[0]

    # Output
    if severity == 1:
        st.success("🟢 Low Severity")
    elif severity == 2:
        st.info("🟡 Moderate Severity")
    elif severity == 3:
        st.warning("🟠 High Severity")
    else:
        st.error("🔴 Very High Severity")