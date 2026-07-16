import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC
from sklearn.metrics import accuracy_score
from sklearn.metrics import classification_report
from sklearn.metrics import confusion_matrix
from sklearn.metrics import ConfusionMatrixDisplay
from sklearn.decomposition import PCA

import pickle

model = pickle.load(open("SVM_dashika.pkl", "rb"))
scaler = pickle.load(open("SVM_scaler.pkl", "rb"))
# --------------------------
# Title
# --------------------------

st.title("🍷 Wine Classification using SVC")

# --------------------------
# Load Dataset
# --------------------------

df = pd.read_csv("Wine.csv")

st.subheader("Dataset")

if st.checkbox("Show Dataset"):
    st.write(df)

# --------------------------
# Features and Target
# --------------------------

X = df.drop("class", axis=1)
y = df["class"]

# --------------------------
# Split
# --------------------------

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# --------------------------
# Scaling
# --------------------------

scaler = StandardScaler()

X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)

# --------------------------
# Train Model
# --------------------------

model = SVC(kernel="rbf")

model.fit(X_train, y_train)

# --------------------------
# Prediction
# --------------------------

y_pred = model.predict(X_test)

accuracy = accuracy_score(y_test, y_pred)

# --------------------------
# Accuracy
# --------------------------

st.subheader("Model Accuracy")

st.success(f"Accuracy : {accuracy*100:.2f}%")

# --------------------------
# Classification Report
# --------------------------

if st.checkbox("Show Classification Report"):

    report = classification_report(
        y_test,
        y_pred,
        output_dict=True
    )

    st.dataframe(pd.DataFrame(report).transpose())

# --------------------------
# Confusion Matrix
# --------------------------

if st.checkbox("Show Confusion Matrix"):

    fig, ax = plt.subplots()

    ConfusionMatrixDisplay.from_predictions(
        y_test,
        y_pred,
        cmap="Blues",
        ax=ax
    )

    st.pyplot(fig)

# --------------------------
# PCA Plot
# --------------------------

if st.checkbox("Show PCA Scatter Plot"):

    scaler2 = StandardScaler()

    X_scaled = scaler2.fit_transform(X)

    pca = PCA(n_components=2)

    X_pca = pca.fit_transform(X_scaled)

    fig, ax = plt.subplots(figsize=(8,6))

    for c in sorted(df["class"].unique()):

        ax.scatter(
            X_pca[y==c,0],
            X_pca[y==c,1],
            label=f"Class {c}"
        )

    ax.set_xlabel("Principal Component 1")
    ax.set_ylabel("Principal Component 2")
    ax.legend()

    st.pyplot(fig)

# --------------------------
# User Prediction
# --------------------------

st.subheader("Predict Wine Class")

user_input=[]

for column in X.columns:
    value=st.number_input(column,float(df[column].min()),float(df[column].max()))
    user_input.append(value)

if st.button("Predict"):

    user_scaled=scaler.transform([user_input])

    prediction=model.predict(user_scaled)

    st.success(f"Predicted Wine Class : {prediction[0]}")