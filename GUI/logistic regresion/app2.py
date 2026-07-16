import streamlit as st
import pandas as pd
import numpy as np
import pickle
import plotly.graph_objects as go
import joblib




# Load the scaler (only if you used StandardScaler)



model = joblib.load("Logistic_Regression.pkl")
scaler = joblib.load("Scaler.pkl")


# -----------------------------
# PAGE CONFIG
# -----------------------------
st.set_page_config(
    page_title="Heart Disease Prediction",
    page_icon="❤️",
    layout="wide"
)

# -----------------------------
# CUSTOM CSS
# -----------------------------
st.markdown("""
<style>

.stApp{
    background:#0E1117;
    color:white;
}

.main-title{
font-size:40px;
font-weight:bold;
color:#4CAF50;
text-align:center;
}

.subtitle{
text-align:center;
color:lightgray;
font-size:18px;
}

.card{
background:#1E1E2F;
padding:20px;
border-radius:15px;
box-shadow:0px 5px 15px rgba(0,0,0,0.3);
}

.metric{
background:#262730;
padding:15px;
border-radius:10px;
text-align:center;
}

</style>
""", unsafe_allow_html=True)

# -----------------------------
# HEADER
# -----------------------------
st.markdown("<div class='main-title'>❤️ Heart Disease Prediction System</div>", unsafe_allow_html=True)

st.markdown("<div class='subtitle'>Logistic Regression Model</div>", unsafe_allow_html=True)

st.write("")

# -----------------------------
# SIDEBAR
# -----------------------------
st.sidebar.title("🏥 Dashboard")

st.sidebar.success("Model Loaded Successfully")

st.sidebar.info("""
Dataset : Heart Disease UCI

Algorithm : Logistic Regression

Author : Your Name
""")

# -----------------------------
# INPUTS
# -----------------------------
left,right = st.columns(2)

with left:

    age = st.slider("Age",20,80,45)

    sex = st.selectbox("Sex",[1,0],format_func=lambda x:"Male" if x==1 else "Female")

    cp = st.selectbox("Chest Pain",[0,1,2,3])

    trestbps = st.slider("Resting BP",80,220,120)

    chol = st.slider("Cholesterol",100,600,200)

    fbs = st.selectbox("Fasting Blood Sugar",[0,1])

    restecg = st.selectbox("Rest ECG",[0,1,2])

with right:

    thalach = st.slider("Maximum Heart Rate",60,220,150)

    exang = st.selectbox("Exercise Angina",[0,1])

    oldpeak = st.slider("Old Peak",0.0,6.5,1.0)

    slope = st.selectbox("Slope",[0,1,2])

    ca = st.selectbox("Major Vessels",[0,1,2,3,4])

    thal = st.selectbox("Thal",[0,1,2,3])

st.write("")

# -----------------------------
# BUTTON
# -----------------------------
if st.button("🔍 Predict",use_container_width=True):

    data = np.array([[

        age,
        sex,
        cp,
        trestbps,
        chol,
        fbs,
        restecg,
        thalach,
        exang,
        oldpeak,
        slope,
        ca,
        thal

    ]])

    scaled = scaler.transform(data)

    prediction = model.predict(scaled)[0]

    probability = model.predict_proba(scaled)[0][1]

    st.write("")

    # Gauge Chart

    fig = go.Figure(go.Indicator(
        mode="gauge+number",
        value=probability*100,
        title={'text':"Heart Disease Risk %"},
        gauge={
            'axis':{'range':[0,100]},
            'bar':{'color':"red"},
            'steps':[
                {'range':[0,40],'color':'green'},
                {'range':[40,70],'color':'orange'},
                {'range':[70,100],'color':'red'}
            ]
        }
    ))

    st.plotly_chart(fig,use_container_width=True)

    # Result

    if prediction==1:

        st.error("⚠️ High Risk of Heart Disease")

    else:

        st.success("❤️ Low Risk of Heart Disease")

    st.progress(float(probability))

    st.subheader("Prediction Probability")

    st.write(f"**{probability*100:.2f}%**")

    st.write("---")

    st.subheader("Patient Summary")

    summary = pd.DataFrame({

        "Feature":[
            "Age",
            "Sex",
            "Chest Pain",
            "Blood Pressure",
            "Cholesterol",
            "Max Heart Rate",
            "Old Peak"
        ],

        "Value":[
            age,
            "Male" if sex else "Female",
            cp,
            trestbps,
            chol,
            thalach,
            oldpeak
        ]

    })

    st.table(summary)

# -----------------------------
# FOOTER
# -----------------------------
st.write("---")

col1,col2,col3,col4 = st.columns(4)

with col1:
    st.metric("Algorithm","Logistic Regression")

with col2:
    st.metric("Features","13")

with col3:
    st.metric("Target","Heart Disease")

with col4:
    st.metric("Status","Ready ✅")