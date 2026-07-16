import streamlit as st
import pandas as pd
import numpy as np
from sklearn.preprocessing import LabelEncoder

# -----------------------------
# Page Configuration
# -----------------------------
st.set_page_config(page_title="Data Cleaning Tool", layout="wide")

st.title("🧹 Automatic Data Cleaning Tool")

# -----------------------------
# Upload Dataset
# -----------------------------
uploaded_file = st.file_uploader("Upload CSV File", type=["csv"])

if uploaded_file is not None:

    df = pd.read_csv(uploaded_file)
    original_df = df.copy()

    st.subheader("Original Dataset")
    st.dataframe(df)

    # -----------------------------
    # Sidebar Options
    # -----------------------------
    st.sidebar.header("Cleaning Options")

    remove_duplicates = st.sidebar.checkbox("Remove Duplicate Rows")
    fill_missing = st.sidebar.checkbox("Fill Missing Values")
    encode = st.sidebar.checkbox("Encode Categorical Columns")
    remove_outliers = st.sidebar.checkbox("Remove Outliers")

    clean = st.sidebar.button("Clean Dataset")

    if clean:

        report = []

        # -----------------------------
        # Remove Duplicate Rows
        # -----------------------------
        if remove_duplicates:

            duplicate_count = df.duplicated().sum()

            df = df.drop_duplicates()

            report.append(f"Removed {duplicate_count} duplicate rows.")

        # -----------------------------
        # Fill Missing Values
        # -----------------------------
        if fill_missing:

            numeric_cols = df.select_dtypes(include=np.number).columns
            categorical_cols = df.select_dtypes(include="object").columns

            for col in numeric_cols:

                missing = df[col].isnull().sum()

                if missing > 0:

                    df[col] = df[col].fillna(df[col].median())

                    report.append(
                        f"{col}: Filled {missing} missing values with Median."
                    )

            for col in categorical_cols:

                missing = df[col].isnull().sum()

                if missing > 0:

                    df[col] = df[col].fillna(df[col].mode()[0])

                    report.append(
                        f"{col}: Filled {missing} missing values with Mode."
                    )

        # -----------------------------
        # Encode Categorical Columns
        # -----------------------------
        if encode:

            encoder = LabelEncoder()

            categorical_cols = df.select_dtypes(include="object").columns

            for col in categorical_cols:

                df[col] = encoder.fit_transform(df[col])

                report.append(f"{col}: Label Encoded.")

        # -----------------------------
        # Remove Outliers
        # -----------------------------
        if remove_outliers:

            numeric_cols = df.select_dtypes(include=np.number).columns

            for col in numeric_cols:

                Q1 = df[col].quantile(0.25)
                Q3 = df[col].quantile(0.75)

                IQR = Q3 - Q1

                lower = Q1 - 1.5 * IQR
                upper = Q3 + 1.5 * IQR

                before = len(df)

                df = df[
                    (df[col] >= lower) &
                    (df[col] <= upper)
                ]

                removed = before - len(df)

                if removed > 0:

                    report.append(
                        f"{col}: Removed {removed} outliers."
                    )

        # -----------------------------
        # Cleaned Dataset
        # -----------------------------
        st.subheader("✅ Cleaned Dataset")

        st.dataframe(df)

        # -----------------------------
        # Comparison Table
        # -----------------------------
        comparison = pd.DataFrame({

            "Property": [
                "Rows",
                "Columns",
                "Missing Values",
                "Duplicate Rows"
            ],

            "Before": [
                original_df.shape[0],
                original_df.shape[1],
                original_df.isnull().sum().sum(),
                original_df.duplicated().sum()
            ],

            "After": [
                df.shape[0],
                df.shape[1],
                df.isnull().sum().sum(),
                df.duplicated().sum()
            ]

        })

        st.subheader("Before vs After")

        st.table(comparison)

        # -----------------------------
        # Cleaning Report
        # -----------------------------
        st.subheader("Cleaning Report")

        for item in report:
            st.success(item)

        # -----------------------------
        # Download Button
        # -----------------------------
        st.download_button(
            label="Download Cleaned Dataset",
            data=df.to_csv(index=False),
            file_name="cleaned_dataset.csv",
            mime="text/csv"
        )

else:

    st.info("Please upload a CSV file to begin.")