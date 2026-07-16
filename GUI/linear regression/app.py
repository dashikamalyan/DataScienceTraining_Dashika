import streamlit as st
import pickle
import numpy as np

# Load trained model
model = pickle.load(open("Linear_Regression_Dashika.pkl","rb"))

# Page Title
st.title("📊 Europe Sales Record Prediction")

st.markdown("---")

st.header("Predict Unit Cost")

st.write("Enter the number of units sold.")

# Input
units_sold = st.number_input(
    "Units Sold",
    min_value=1,
    value=100
)

st.markdown("---")

# Predict Button
if st.button("Predict Unit Cost"):

    prediction = model.predict([[units_sold]])

    st.success("Prediction Successful!")

    st.metric(
        label="Predicted Unit Cost",
        value=f"{prediction[0]:.2f}"
    )

st.markdown("---")

st.info("Machine Learning Project - Europe Sales Record")
