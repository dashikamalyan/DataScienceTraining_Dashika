import streamlit as st
import pandas as pd
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.neighbors import NearestNeighbors

# -----------------------
# Load Dataset
# -----------------------
df = pd.read_csv("movie.csv")
import pickle

model = pickle.load(open("KNNmodel.pkl", "rb"))
sc = pickle.load(open("KNNscaler.pkl", "rb"))
encoders = pickle.load(open("KNNencoders.pkl", "rb"))
# Save original movie names
movie_names = df["Movie_Name"]

# Encode categorical columns
encoders = {}

for col in df.columns:
    if df[col].dtype == "object":
        le = LabelEncoder()
        df[col] = le.fit_transform(df[col])
        encoders[col] = le

# Features
X = df.drop("Movie_Name", axis=1)

# Scale Data
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# Train Model
model = NearestNeighbors(n_neighbors=5)
model.fit(X_scaled)

# -----------------------
# Streamlit GUI
# -----------------------

st.set_page_config(
    page_title="Movie Recommendation System",
    page_icon="🎬",
    layout="wide"
)

# -----------------------
# Custom CSS
# -----------------------
st.markdown("""
<style>

/* Main Background */
.stApp{
    background: linear-gradient(to right,#141E30,#243B55);
}

/* Title */
.title{
    text-align:center;
    color:#FFD700;
    font-size:50px;
    font-weight:bold;
}

.subtitle{
    text-align:center;
    color:white;
    font-size:20px;
    margin-bottom:30px;
}

/* Sidebar */
[data-testid="stSidebar"]{
    background:#1f2937;
}

[data-testid="stSidebar"] *{
    color:white;
}

/* Button */
.stButton>button{
    width:100%;
    background:linear-gradient(90deg,#ff512f,#dd2476);
    color:white;
    font-size:20px;
    font-weight:bold;
    border:none;
    border-radius:10px;
    padding:12px;
}

.stButton>button:hover{
    background:linear-gradient(90deg,#36d1dc,#5b86e5);
    color:white;
}

/* Recommendation Card */
.movie-card{
    background:white;
    color:black;
    border-radius:15px;
    padding:18px;
    margin-top:12px;
    box-shadow:0px 4px 12px rgba(0,0,0,0.3);
    font-size:22px;
    font-weight:bold;
    transition:0.3s;
}

.movie-card:hover{
    background:#ffe082;
    transform:scale(1.02);
}

/* Success Box */
[data-testid="stAlert"]{
    font-size:20px;
    font-weight:bold;
}

</style>
""", unsafe_allow_html=True)

# -----------------------
# Header
# -----------------------

st.markdown(
    "<div class='title'>🎬 Movie Recommendation System</div>",
    unsafe_allow_html=True
)

st.markdown(
    "<div class='subtitle'>Find your next favorite movie 🍿</div>",
    unsafe_allow_html=True
)

# -----------------------
# Sidebar Inputs
# -----------------------

st.sidebar.title("🎯 Movie Preferences")

genre = st.sidebar.selectbox(
    "🎭 Genre",
    encoders["Genre"].classes_
)

director = st.sidebar.selectbox(
    "🎬 Director",
    encoders["Director"].classes_
)

lead_star = st.sidebar.selectbox(
    "⭐ Lead Star",
    encoders["Lead_Star"].classes_
)

budget = st.sidebar.number_input(
    "💰 Budget (INR)",
    value=50000000
)

screens = st.sidebar.number_input(
    "🏢 Number of Screens",
    value=100
)

franchise = st.sidebar.selectbox(
    "🎞️ Franchise",
    encoders["Whether_Franchise"].classes_
)

remake = st.sidebar.selectbox(
    "🔄 Remake",
    encoders["Whether_Remake"].classes_
)

st.sidebar.markdown("---")
st.sidebar.write("Developed using ❤️ Streamlit + Machine Learning")

# -----------------------
# Recommendation
# -----------------------

if st.button("🎥 Recommend Movies"):

    sample = df.iloc[0].copy()

    sample["Genre"] = encoders["Genre"].transform([genre])[0]
    sample["Director"] = encoders["Director"].transform([director])[0]
    sample["Lead_Star"] = encoders["Lead_Star"].transform([lead_star])[0]
    sample["Budget(INR)"] = budget
    sample["Number_of_Screens"] = screens
    sample["Whether_Franchise"] = encoders["Whether_Franchise"].transform([franchise])[0]
    sample["Whether_Remake"] = encoders["Whether_Remake"].transform([remake])[0]

    sample = sample.drop("Movie_Name")

    sample_scaled = scaler.transform([sample])

    distance, index = model.kneighbors(sample_scaled)

    st.success("🍿 Top Recommended Movies")

    col1, col2 = st.columns(2)

    for count, i in enumerate(index[0]):

        card = f"""
        <div class='movie-card'>
            🎥 {movie_names.iloc[i]}
        </div>
        """

        if count % 2 == 0:
            col1.markdown(card, unsafe_allow_html=True)
        else:
            col2.markdown(card, unsafe_allow_html=True)