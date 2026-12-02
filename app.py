import base64
import pandas as pd
import streamlit as st

# Set the page title and "about" section
st.set_page_config(
    page_title="GTA VI Analytics & Reviews",
    layout="wide",
    initial_sidebar_state="expanded",
    menu_items={
        "About": "Analysis of the first data available for the GTA VI video game on launch day, including reviews and scores across various gaming platforms."
    },
)

# CSS decorations
st.markdown(
    """
    <style>
    .st-key-box_intestazione,
    .st-key-box_metriche,
    .st-key-box_footer {
        background-color: rgba(10, 15, 28, 0.78);
        padding: 20px 24px;
        border-radius: 14px;
        border: 1px solid rgba(255, 255, 255, 0.15);
        backdrop-filter: blur(6px);
    }
    .st-key-box_intestazione h1,
    .st-key-box_intestazione h2,
    .st-key-box_intestazione h3 {
        color: #ffffff;
        margin-top: 0;
    }
    .st-key-box_metriche [data-testid="stMetricLabel"],
    .st-key-box_metriche [data-testid="stMetricValue"],
    .st-key-box_metriche [data-testid="stMetricDelta"],
    .st-key-box_metriche [data-testid="stMetricDelta"] * {
        color: #ffffff !important;
    }
    .st-key-box_footer p,
    .st-key-box_footer a {
        color: #ffffff;
        margin: 0;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# Load new parquet GTA VI DataFrame 
@st.cache_data
def load_parquet(path: str) -> pd.DataFrame:
    reviews = pd.read_parquet(path)
    reviews.index = pd.RangeIndex(start=1, stop=len(reviews) + 1)
    return reviews

# Set a background image (GTA VI themed)
def set_bg_from_local(image_path: str, mime_type: str = "image/jpeg"):
    with open(image_path, "rb") as f:
        encoded = base64.b64encode(f.read()).decode()
    st.markdown(
        f"""
        <style>
        .stApp {{
            background-image: url("data:{mime_type};base64,{encoded}");
            background-size: cover;
            background-position: center;
            background-repeat: no-repeat;
            background-attachment: fixed;
        }}
        </style>
        """,
        unsafe_allow_html=True,
    )


def most_voted_score(df: pd.DataFrame, column: str):
    count = df[column].value_counts()
    top_score = count.idxmax()
    num_votes = int(count.max())

    min_score = df[column].min()
    num_min_votes = int((df[column] == min_score).sum())

    return top_score, num_votes, min_score, num_min_votes


def avg_score(df: pd.DataFrame, column: str) -> float:
    return round(float(df[column].mean()), 2)


def avg_review(df: pd.DataFrame, column: str):
    return df[column].value_counts().idxmax()


def platform(df: pd.DataFrame, column: str):
    return df[column].value_counts().idxmax()


def main():
    set_bg_from_local("GTAVI.jpeg", mime_type="image/jpeg")

    col_sx, _ = st.columns([2, 6])
    with col_sx:
        with st.container(key="box_intestazione"):
            st.title("GTA VI")
            st.header("Analytics & Reviews")
            st.subheader(
                "Analysis of the first data available on the GTA VI video game, "
                "including reviews and scores on various gaming platforms"
            )

    reviews = load_parquet("dati_gta6_puliti.parquet")

    top_score, num_votes, min_score, num_min_votes = most_voted_score(reviews, "score")
    a_score = avg_score(reviews, "score")
    a_review = avg_review(reviews, "rating")

    # metric card qto extract information on scores and ratings
    with st.container(key="box_metriche"):
        m1, m2, m3, m4 = st.columns(4)
        with m1:
            st.metric("Most voted score", top_score, f"{num_votes} votes")
        with m2:
            st.metric("Lowest score", min_score, f"{num_min_votes} votes")
        with m3:
            st.metric("Medium score", a_score)
        with m4:
            st.metric("Medium rate", a_review)

    game_platform = platform(reviews, "platform")
    print(game_platform)

    # small acknowledgements box
    st.markdown("<br>", unsafe_allow_html=True)
    col_foot, _ = st.columns([2, 6])
    with col_foot:
        with st.container(key="box_footer"):
            st.markdown(
                "**Thank you for visiting!**  \n"
                "Dataset source: [Kaggle](https://www.kaggle.com/)"
            )


if __name__ == "__main__":
    main()