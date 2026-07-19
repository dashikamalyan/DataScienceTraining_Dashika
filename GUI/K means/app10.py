import streamlit as st
import pandas as pd
import joblib
import matplotlib.pyplot as plt
import seaborn as sns


# =====================================================
# PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="Customer Segmentation App",
    page_icon="👥",
    layout="wide"
)


# =====================================================
# LOAD DATA AND MODEL
# =====================================================

@st.cache_data
def load_data():
    return pd.read_csv("mall.csv")


@st.cache_resource
def load_model():
    return joblib.load("kmeans_model.pkl")


df = load_data()
kmeans = load_model()


# =====================================================
# CREATE CLUSTERS AUTOMATICALLY
# =====================================================

features = [
    "Age",
    "Annual Income (k$)",
    "Spending Score (1-100)"
]

# Create cluster labels using the saved model
df["Cluster"] = kmeans.predict(df[features])


# =====================================================
# TITLE
# =====================================================

st.title("👥 Customer Segmentation System")

st.write(
    """
    Enter customer information to automatically identify
    the customer group based on similar customer behavior.
    """
)


# =====================================================
# CUSTOMER INPUT
# =====================================================

st.header("🧑 Enter Customer Information")

col1, col2, col3 = st.columns(3)


with col1:
    age = st.number_input(
        "Age",
        min_value=1,
        max_value=100,
        value=25
    )


with col2:
    income = st.number_input(
        "Annual Income (k$)",
        min_value=0,
        max_value=200,
        value=50
    )


with col3:
    spending_score = st.number_input(
        "Spending Score (1-100)",
        min_value=1,
        max_value=100,
        value=50
    )


# =====================================================
# ANALYZE CUSTOMER
# =====================================================

if st.button("🔍 Analyze Customer", use_container_width=True):

    new_customer = pd.DataFrame(
        [[age, income, spending_score]],
        columns=features
    )

    # Predict automatically
    predicted_cluster = kmeans.predict(new_customer)[0]

    # Get cluster averages
    cluster_summary = df.groupby("Cluster")[features].mean().round(2)

    # Get this cluster's averages
    cluster_age = cluster_summary.loc[
        predicted_cluster, "Age"
    ]

    cluster_income = cluster_summary.loc[
        predicted_cluster, "Annual Income (k$)"
    ]

    cluster_spending = cluster_summary.loc[
        predicted_cluster, "Spending Score (1-100)"
    ]


    # =================================================
    # DETERMINE CUSTOMER GROUP DESCRIPTION
    # =================================================

    if cluster_income >= 70 and cluster_spending >= 60:

        group_name = "💎 High-Value Customer"

        description = (
            "This customer group has high income "
            "and high spending behavior."
        )

        recommendation = (
            "Offer premium products, loyalty rewards, "
            "and exclusive offers."
        )


    elif cluster_income >= 70 and cluster_spending < 60:

        group_name = "💰 High Income, Low Spending"

        description = (
            "This customer group has high income "
            "but relatively low spending."
        )

        recommendation = (
            "Use personalized discounts and special "
            "offers to encourage more spending."
        )


    elif cluster_income < 70 and cluster_spending >= 60:

        group_name = "🛍️ High-Spending Customer"

        description = (
            "This customer group spends a high amount "
            "relative to its income."
        )

        recommendation = (
            "Offer loyalty programs and frequent "
            "customer rewards."
        )


    else:

        group_name = "👤 Average Customer"

        description = (
            "This customer group has moderate income "
            "and spending behavior."
        )

        recommendation = (
            "Use regular marketing campaigns "
            "and general promotions."
        )


    # =================================================
    # DISPLAY RESULT
    # =================================================

    st.divider()

    st.header("🎯 Customer Analysis Result")

    st.success(
        f"Customer Group: {predicted_cluster}\n\n"
        f"{group_name}"
    )

    st.write(description)

    st.info(
        f"💡 Recommendation: {recommendation}"
    )


    # =================================================
    # CUSTOMER DETAILS
    # =================================================

    st.subheader("📋 Customer Details")

    result_col1, result_col2, result_col3 = st.columns(3)

    with result_col1:
        st.metric("Age", age)

    with result_col2:
        st.metric("Annual Income", f"${income}k")

    with result_col3:
        st.metric("Spending Score", spending_score)


    # =================================================
    # COMPARE WITH GROUP AVERAGE
    # =================================================

    st.subheader("📊 Average Characteristics of This Group")

    avg_col1, avg_col2, avg_col3 = st.columns(3)

    with avg_col1:
        st.metric(
            "Average Age",
            cluster_age
        )

    with avg_col2:
        st.metric(
            "Average Income",
            f"${cluster_income}k"
        )

    with avg_col3:
        st.metric(
            "Average Spending Score",
            cluster_spending
        )


# =====================================================
# CUSTOMER GROUP GUIDE
# =====================================================

st.divider()

st.header("📖 Customer Group Guide")

st.write(
    """
    The groups below are automatically created by the K-Means
    model based on similarities between customers.
    """
)


for cluster_number in sorted(df["Cluster"].unique()):

    cluster_data = df[
        df["Cluster"] == cluster_number
    ]

    avg_age = cluster_data["Age"].mean()

    avg_income = cluster_data[
        "Annual Income (k$)"
    ].mean()

    avg_spending = cluster_data[
        "Spending Score (1-100)"
    ].mean()


    if avg_income >= 70 and avg_spending >= 60:

        group_name = "💎 High-Value Customers"

        description = (
            "High income and high spending customers."
        )


    elif avg_income >= 70 and avg_spending < 60:

        group_name = "💰 High Income, Low Spending"

        description = (
            "High income but relatively low spending."
        )


    elif avg_income < 70 and avg_spending >= 60:

        group_name = "🛍️ High-Spending Customers"

        description = (
            "Customers who spend a high amount."
        )


    else:

        group_name = "👤 Average Customers"

        description = (
            "Customers with moderate income and spending."
        )


    with st.expander(
        f"Customer Group {cluster_number} — {group_name}"
    ):

        st.write(description)

        st.write(
            f"""
            **Average Age:** {avg_age:.2f}

            **Average Annual Income:** ${avg_income:.2f}k

            **Average Spending Score:** {avg_spending:.2f}
            """
        )


# =====================================================
# VISUALIZATION
# =====================================================

st.divider()

st.header("📈 Customer Groups Visualization")


fig, ax = plt.subplots(figsize=(10, 6))


sns.scatterplot(
    data=df,
    x="Annual Income (k$)",
    y="Spending Score (1-100)",
    hue="Cluster",
    palette="Set1",
    s=100,
    ax=ax
)


# Get centroids
centroids = kmeans.cluster_centers_


# Plot centroids
ax.scatter(
    centroids[:, 1],
    centroids[:, 2],
    c="black",
    marker="X",
    s=300,
    label="Group Centers"
)


ax.set_title(
    "Customer Groups Based on Income and Spending"
)

ax.set_xlabel(
    "Annual Income (k$)"
)

ax.set_ylabel(
    "Spending Score (1-100)"
)

ax.legend()


st.pyplot(fig)