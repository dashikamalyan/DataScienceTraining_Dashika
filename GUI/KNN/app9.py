import streamlit as st
import pandas as pd

from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.ensemble import RandomForestClassifier
from sklearn.neighbors import NearestNeighbors


# =====================================================
# PAGE CONFIG
# =====================================================

st.set_page_config(
    page_title="Movie Recommendation System",
    page_icon="🎬",
    layout="wide"
)


# =====================================================
# CUSTOM CSS
# =====================================================

st.markdown("""
<style>

/* Main Background */
.stApp {
    background-color: #101018;
}

/* Main Container */
.block-container {
    max-width: 1100px;
    padding-top: 35px;
    padding-bottom: 40px;
}

/* Title */
.main-title {
    text-align: center;
    font-size: 48px;
    font-weight: bold;
    color: #ffffff;
    margin-bottom: 8px;
}

/* Subtitle */
.subtitle {
    text-align: center;
    font-size: 19px;
    color: #c5c5c5;
    margin-bottom: 35px;
}

/* Section Title */
.section-title {
    color: #ffffff;
    font-size: 28px;
    font-weight: bold;
    margin-top: 20px;
    margin-bottom: 25px;
}

/* Labels */
label {
    color: #ffffff !important;
    font-weight: 600 !important;
}

/* Select Boxes */
div[data-baseweb="select"] > div {
    background-color: #252532 !important;
    color: #ffffff !important;
    border: 1px solid #555566 !important;
    border-radius: 8px !important;
}

div[data-baseweb="select"] span {
    color: #ffffff !important;
}

/* Dropdown */
[data-baseweb="popover"] {
    background-color: #252532 !important;
}

[data-baseweb="menu"] {
    background-color: #252532 !important;
}

[role="option"] {
    color: #ffffff !important;
}

/* Number Inputs */
input {
    background-color: #252532 !important;
    color: #ffffff !important;
}

/* Button */
.stButton > button {
    background-color: #ff416c;
    color: white;
    border: none;
    border-radius: 10px;
    font-size: 18px;
    font-weight: bold;
    padding: 12px 25px;
    min-height: 52px;
}

.stButton > button:hover {
    background-color: #ff174f;
    color: white;
}

/* Genre Prediction Box */
.prediction-box {
    background-color: #243b2f;
    border: 1px solid #3d7650;
    color: white;
    padding: 20px;
    border-radius: 12px;
    text-align: center;
    font-size: 23px;
    font-weight: bold;
    margin-top: 30px;
    margin-bottom: 25px;
}

/* Recommendation Heading */
.recommend-title {
    text-align: center;
    color: white;
    font-size: 30px;
    font-weight: bold;
    margin-top: 25px;
    margin-bottom: 20px;
}

/* Movie Cards */
.movie-card {
    background-color: #22222e;
    color: #ffffff;
    border: 1px solid #444455;
    border-radius: 12px;
    padding: 20px;
    margin: 10px 0px;
    font-size: 20px;
    font-weight: bold;
}

/* Footer */
.footer {
    text-align: center;
    color: #777777;
    margin-top: 50px;
    font-size: 14px;
}

</style>
""", unsafe_allow_html=True)


# =====================================================
# LOAD DATASET
# =====================================================

@st.cache_data
def load_data():

    data = pd.read_csv("movie.csv")

    return data


df = load_data()


# Save original movie names
movie_names = df["Movie_Name"].copy()


# =====================================================
# ENCODE DATA
# =====================================================

@st.cache_resource
def prepare_data(data):

    data = data.copy()

    encoders = {}

    for col in data.columns:

        if data[col].dtype == "object":

            le = LabelEncoder()

            data[col] = le.fit_transform(
                data[col].astype(str)
            )

            encoders[col] = le

    return data, encoders


df_encoded, encoders = prepare_data(df)


# =====================================================
# TRAIN MODELS ONLY ONCE
# =====================================================

@st.cache_resource
def train_models(data):

    # ---------------------------------------------
    # GENRE PREDICTION MODEL
    # ---------------------------------------------

    X_genre = data.drop(
        ["Movie_Name", "Genre"],
        axis=1
    )

    y_genre = data["Genre"]


    genre_model = RandomForestClassifier(

        n_estimators=100,

        random_state=42,

        n_jobs=-1

    )


    genre_model.fit(
        X_genre,
        y_genre
    )


    # ---------------------------------------------
    # KNN RECOMMENDATION MODEL
    # ---------------------------------------------

    X = data.drop(
        "Movie_Name",
        axis=1
    )


    scaler = StandardScaler()


    X_scaled = scaler.fit_transform(
        X
    )


    model = NearestNeighbors(

        n_neighbors=10,

        algorithm="auto"

    )


    model.fit(
        X_scaled
    )


    return genre_model, scaler, model


genre_model, scaler, model = train_models(
    df_encoded
)


# =====================================================
# HEADER
# =====================================================

st.markdown(
    """
    <div class="main-title">
        🎬 Movie Recommendation System
    </div>
    """,
    unsafe_allow_html=True
)


st.markdown(
    """
    <div class="subtitle">
        Enter movie details and discover movies you may love 🍿
    </div>
    """,
    unsafe_allow_html=True
)


# =====================================================
# INPUT SECTION
# =====================================================

st.markdown(
    """
    <div class="section-title">
        🎯 Enter Movie Details
    </div>
    """,
    unsafe_allow_html=True
)


# =====================================================
# ROW 1
# =====================================================

col1, col2 = st.columns(2)


with col1:

    director = st.selectbox(

        "🎬 Director",

        encoders["Director"].classes_

    )


with col2:

    lead_star = st.selectbox(

        "⭐ Lead Star",

        encoders["Lead_Star"].classes_

    )


# =====================================================
# ROW 2
# =====================================================

col3, col4 = st.columns(2)


with col3:

    budget = st.number_input(

        "💰 Budget (INR)",

        min_value=0,

        value=50000000,

        step=1000000

    )


with col4:

    screens = st.number_input(

        "🏢 Number of Screens",

        min_value=0,

        value=100,

        step=10

    )


# =====================================================
# ROW 3
# =====================================================

col5, col6 = st.columns(2)


with col5:

    franchise = st.selectbox(

        "🎞️ Whether Franchise",

        encoders[
            "Whether_Franchise"
        ].classes_

    )


with col6:

    remake = st.selectbox(

        "🔄 Whether Remake",

        encoders[
            "Whether_Remake"
        ].classes_

    )


# =====================================================
# RECOMMEND BUTTON
# =====================================================

st.write("")


if st.button(
    "🎥 Predict Genre & Recommend Movies"
):


    # ---------------------------------------------
    # CREATE INPUT SAMPLE
    # ---------------------------------------------

    sample = df_encoded.iloc[0].copy()


    # Encode Director

    sample["Director"] = encoders[
        "Director"
    ].transform(
        [director]
    )[0]


    # Encode Lead Star

    sample["Lead_Star"] = encoders[
        "Lead_Star"
    ].transform(
        [lead_star]
    )[0]


    # Numerical values

    sample["Budget(INR)"] = budget

    sample["Number_of_Screens"] = screens


    # Encode Franchise

    sample["Whether_Franchise"] = encoders[
        "Whether_Franchise"
    ].transform(
        [franchise]
    )[0]


    # Encode Remake

    sample["Whether_Remake"] = encoders[
        "Whether_Remake"
    ].transform(
        [remake]
    )[0]


    # ---------------------------------------------
    # PREDICT GENRE
    # ---------------------------------------------

    genre_input = sample.drop(
        [
            "Movie_Name",
            "Genre"
        ]
    ).to_frame().T


    predicted_genre = genre_model.predict(
        genre_input
    )[0]


    genre_name = encoders[
        "Genre"
    ].inverse_transform(
        [predicted_genre]
    )[0]


    # ---------------------------------------------
    # SHOW PREDICTED GENRE
    # ---------------------------------------------

    st.markdown(
        f"""
        <div class="prediction-box">
            🎭 Predicted Genre: {genre_name}
        </div>
        """,
        unsafe_allow_html=True
    )


    # ---------------------------------------------
    # ADD PREDICTED GENRE
    # ---------------------------------------------

    sample["Genre"] = predicted_genre


    # Remove movie name

    sample = sample.drop(
        "Movie_Name"
    )


    # ---------------------------------------------
    # SCALE INPUT
    # ---------------------------------------------

    sample_scaled = scaler.transform(
        [sample]
    )


    # ---------------------------------------------
    # FIND SIMILAR MOVIES
    # ---------------------------------------------

    distance, indices = model.kneighbors(
        sample_scaled
    )


    # ---------------------------------------------
    # DISPLAY MOVIES
    # ---------------------------------------------

    st.markdown(
        """
        <div class="recommend-title">
            🍿 Top Recommended Movies
        </div>
        """,
        unsafe_allow_html=True
    )


    col1, col2 = st.columns(2)


    count = 0


    for i in indices[0]:


        # Only movies from predicted genre

        if df_encoded.iloc[i]["Genre"] == predicted_genre:


            movie_card = f"""
            <div class="movie-card">
                🎥 {movie_names.iloc[i]}
            </div>
            """


            if count % 2 == 0:

                col1.markdown(
                    movie_card,

                    unsafe_allow_html=True
                )


            else:

                col2.markdown(
                    movie_card,

                    unsafe_allow_html=True
                )


            count += 1


        if count == 6:

            break


    if count == 0:

        st.warning(
            "No matching movies found."
        )


# =====================================================
# FOOTER
# =====================================================

st.markdown(
    """
    <div class="footer">
        🎬 Built with Streamlit • Machine Learning • KNN
    </div>
    """,
    unsafe_allow_html=True
)