import streamlit as st
import joblib
import numpy as np
import pandas as pd

# -------------------------------
# Page Configuration
# -------------------------------
st.set_page_config(
    page_title="Sales Profit Prediction",
    page_icon="📈",
    layout="centered"
)

# -------------------------------
# Load Model
# -------------------------------
model = joblib.load("decision_tree_regressor_dashika.pkl")
df = pd.read_csv("Europe_Sales.csv")

st.subheader("Dataset Preview")

st.dataframe(df.head())

# -------------------------------
# Title
# -------------------------------
st.title("📈 Sales Profit Prediction")
st.write("### Decision Tree Regression Model")

st.markdown("""
Predict the **Total Profit** based on the number of **Units Sold**.
""")

st.divider()

# -------------------------------
# Sidebar
# -------------------------------
st.sidebar.header("Model Information")

st.sidebar.info("""
**Algorithm:** Decision Tree Regressor

**Input Feature**
- Units Sold

**Target**
- Total Profit
""")

# -------------------------------
# User Input
# -------------------------------
units_sold = st.number_input(
    "Enter Units Sold",
    min_value=0,
    value=1000,
    step=1
)

# -------------------------------
# Prediction
# -------------------------------
if st.button("Predict Profit"):

    prediction = model.predict(np.array([[units_sold]]))

    st.success(f"Predicted Total Profit : ${prediction[0]:,.2f}")

    st.balloons()

# -------------------------------
# Footer
# -------------------------------
st.divider()

st.caption("Developed using Streamlit | Decision Tree Regression")