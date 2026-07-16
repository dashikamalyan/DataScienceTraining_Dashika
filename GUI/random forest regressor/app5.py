import streamlit as st
import joblib
import numpy as np
import pandas as pd

# -----------------------------
# Page Configuration
# -----------------------------
st.set_page_config(
    page_title="Salary Prediction",
    page_icon="💼",
    layout="wide"
)

# -----------------------------
# Custom CSS
# -----------------------------
st.markdown("""
<style>

.main{
background-color:#f5f7fa;
}

.title{
text-align:center;
font-size:42px;
font-weight:bold;
color:#0F62FE;
}

.subtitle{
text-align:center;
font-size:18px;
color:gray;
}

.prediction{
padding:20px;
border-radius:15px;
background:#d1fae5;
font-size:28px;
font-weight:bold;
text-align:center;
color:#065f46;
}

</style>
""", unsafe_allow_html=True)

# -----------------------------
# Load Model
# -----------------------------
model = joblib.load("random_forest_regressor.pkl")

# -----------------------------
# Load Dataset
# -----------------------------
df = pd.read_csv("salary_data.csv")

# -----------------------------
# Header
# -----------------------------
st.markdown("<div class='title'>💼 Salary Prediction System</div>", unsafe_allow_html=True)

st.markdown("<div class='subtitle'>Random Forest Regression using Streamlit</div>", unsafe_allow_html=True)

st.write("")

# -----------------------------
# Sidebar
# -----------------------------
st.sidebar.title("📊 Model Information")

st.sidebar.success("Algorithm : Random Forest Regressor")

st.sidebar.write("### Dataset")

st.sidebar.write("Feature : YearsExperience")

st.sidebar.write("Target : Salary")

st.sidebar.write("Rows :", len(df))

st.sidebar.write("Columns :", len(df.columns))

# -----------------------------
# Layout
# -----------------------------
col1,col2 = st.columns([1,1])

with col1:

    st.subheader("📥 Enter Experience")

    years = st.slider(
        "Years of Experience",
        min_value=float(df["YearsExperience"].min()),
        max_value=float(df["YearsExperience"].max()),
        value=5.0,
        step=0.1
    )

    if st.button("🚀 Predict Salary", use_container_width=True):

        prediction = model.predict([[years]])

        st.markdown(
        f"<div class='prediction'>💰 Predicted Salary<br><br>₹ {prediction[0]:,.2f}</div>",
        unsafe_allow_html=True
        )

        st.balloons()

with col2:

    st.subheader("📄 Dataset Preview")

    st.dataframe(df, use_container_width=True)

# -----------------------------
# Statistics
# -----------------------------
st.write("")

st.subheader("📈 Dataset Statistics")

c1,c2,c3=st.columns(3)

c1.metric("Minimum Salary",f"₹ {df['Salary'].min():,.0f}")

c2.metric("Maximum Salary",f"₹ {df['Salary'].max():,.0f}")

c3.metric("Average Salary",f"₹ {df['Salary'].mean():,.0f}")

# -----------------------------
# Scatter Plot
# -----------------------------
st.subheader("📊 Experience vs Salary")

chart = pd.DataFrame(df)

st.scatter_chart(
    chart,
    x="YearsExperience",
    y="Salary",
    use_container_width=True
)

# -----------------------------
# Footer
# -----------------------------
st.markdown("---")

st.markdown(
"<center><h4>✨ Random Forest Regression Salary Predictor ✨</h4></center>",
unsafe_allow_html=True
)