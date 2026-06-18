import streamlit as st
import pickle
import difflib
import pandas as pd

from poster import fetch_poster

# ------------------------------------------------
# PAGE CONFIG
# ------------------------------------------------

st.set_page_config(
    page_title="CineMatch AI",
    page_icon="🎬",
    layout="wide"
)

# ------------------------------------------------
# NETFLIX THEME
# ------------------------------------------------

st.markdown("""
<style>

[data-testid="stAppViewContainer"]{
    background-color:#141414;
}

[data-testid="stSidebar"]{
    background-color:#0d0d0d;
}

h1,h2,h3,h4{
    color:white;
}

.movie-card{
    background:#1f1f1f;
    padding:20px;
    border-radius:15px;
    margin-bottom:15px;
}

.stButton button{
    background-color:#E50914;
    color:white;
    border:none;
    border-radius:10px;
    height:50px;
    font-size:18px;
    width:100%;
}

</style>
""", unsafe_allow_html=True)

# ------------------------------------------------
# LOAD DATA
# ------------------------------------------------

movies = pd.read_csv("movies.csv")

with open("similarity.pkl", "rb") as f:
    similarity = pickle.load(f)

# ------------------------------------------------
# SIDEBAR
# ------------------------------------------------

with st.sidebar:

    st.title("🎬 CineMatch AI")

    st.markdown("---")

    st.write(
        "Machine Learning Movie Recommendation System"
    )

    st.markdown("---")

    st.write("Created by Adem Fathalli")

# ------------------------------------------------
# HEADER
# ------------------------------------------------

st.title("🎬 CineMatch AI")

st.write(
    "Discover movies you'll love using Machine Learning."
)

# ------------------------------------------------
# DASHBOARD
# ------------------------------------------------

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "Movies",
        len(movies)
    )

with col2:

    if 'director' in movies.columns:
        st.metric(
            "Directors",
            movies['director'].nunique()
        )

with col3:

    if 'genres' in movies.columns:
        st.metric(
            "Genres",
            movies['genres'].nunique()
        )

st.divider()

# ------------------------------------------------
# SEARCH
# ------------------------------------------------

movie_name = st.selectbox(
    "🎥 Search Movie",
    sorted(movies['title'].unique())
)

# ------------------------------------------------
# RECOMMEND BUTTON
# ------------------------------------------------

if st.button("Recommend Movies"):

    with st.spinner(
        "🎬 Finding the perfect movies for you..."
    ):

        list_of_all_titles = movies['title'].tolist()

        find_close_match = difflib.get_close_matches(
            movie_name,
            list_of_all_titles
        )

        if len(find_close_match) == 0:

            st.error("Movie not found.")
            st.stop()

        close_match = find_close_match[0]

        index_of_the_movie = movies[
            movies.title == close_match
        ]['index'].values[0]

        similarity_score = list(
            enumerate(
                similarity[index_of_the_movie]
            )
        )

        sorted_similar_movies = sorted(
            similarity_score,
            key=lambda x: x[1],
            reverse=True
        )

    st.success("Recommendations Ready!")

    st.subheader(
        f"Because you liked: {close_match}"
    )

    count = 1

    for movie in sorted_similar_movies[1:11]:

        index = movie[0]

        title = movies[
            movies.index == index
        ]['title'].values[0]

        score = round(
            movie[1] * 100,
            2
        )

        try:

            genre = movies[
                movies.index == index
            ]['genres'].values[0]

        except:

            genre = "Unknown"

        poster = fetch_poster(title)

        col1, col2 = st.columns([1, 3])

        with col1:

            if poster:

                st.image(
                    poster,
                    width=180
                )

            else:

                st.image(
                    "https://via.placeholder.com/180x270?text=No+Poster",
                    width=180
                )

        with col2:

            st.subheader(
                f"{count}. {title}"
            )

            st.write(
                f"🎭 {genre}"
            )

            st.write(
                f"⭐ Similarity Score: {score}%"
            )

            st.progress(
                min(score / 100, 1.0)
            )

            if score >= 75:

                st.success(
                    "🔥 Highly Recommended"
                )

            elif score >= 50:

                st.warning(
                    "👍 Good Match"
                )

            else:

                st.info(
                    "🙂 Worth Trying"
                )

        st.markdown("---")

        count += 1

# ------------------------------------------------
# TOP GENRES
# ------------------------------------------------

st.subheader(
    "📊 Most Popular Genres"
)

try:

    genre_count = (
        movies['genres']
        .value_counts()
        .head(10)
    )

    st.bar_chart(
        genre_count
    )

except:
    pass

# ------------------------------------------------
# FOOTER
# ------------------------------------------------

st.markdown("---")

st.caption(
    "Built with Streamlit • TF-IDF • Cosine Similarity • Scikit-Learn"
)