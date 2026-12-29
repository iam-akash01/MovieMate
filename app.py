
import streamlit as st
from recommender import recommend_movies, movies

# Page configuration
st.set_page_config(
    page_title="MovieMate",
    page_icon="🎬",
    layout="wide"
)

# Custom styling
st.markdown("""
<style>
.stApp {
    background-color: #101014;
}

h1, h2, h3, p, label {
    color: white !important;
}

div[data-baseweb="select"] {
    background-color: #202028;
}

.stButton button {
    background-color: #e50914;
    color: white;
    border-radius: 8px;
    border: none;
    height: 45px;
    font-weight: bold;
    width: 100%;
}

.stButton button:hover {
    background-color: #b80710;
    color: white;
}
</style>
""", unsafe_allow_html=True)

# Header
st.title("🎬 MovieMate")
st.markdown("### Discover movies you'll love!")
st.write("Search for a movie and find similar movies based on your interests.")

st.divider()

# Get all movie titles
movie_titles = sorted(
    movies["title"].dropna().astype(str).unique().tolist()
)

# Search bar with autocomplete
selected_movie = st.selectbox(
    "🔍 Search for a movie",
    options=movie_titles,
    index=None,
    placeholder="Start typing a movie name...",
)

# Recommendation button
if st.button("✨ Recommend Movies"):

    if selected_movie:

        with st.spinner("Finding movies for you..."):

            results = recommend_movies(selected_movie)

        if results:
            st.success(f"Movies similar to {selected_movie}")

            st.subheader("Your Recommendations")

            # Display recommendations
            cols = st.columns(5)

            for i, name in enumerate(results):
                with cols[i]:
                    st.markdown(f"### {i + 1}")
                    st.write(name)

        else:
            st.warning("No recommendations found.")

    else:
        st.warning("Please select a movie first.")
