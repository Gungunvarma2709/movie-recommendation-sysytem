

import streamlit as st
import pickle
import pandas as pd

# Load movie data and similarity matrix
movies_dict = pickle.load(open('movie_dict.pkl', 'rb'))
movies = pd.DataFrame(movies_dict)
similarity = pickle.load(open('similarity.pkl', 'rb'))

# Function to recommend movies
def recommend(movie):
    movie_index = movies[movies['title'] == movie].index[0]
    distances = similarity[movie_index]
    movies_list = sorted(list(enumerate(distances)), reverse=True, key=lambda x: x[1])[1:6]

    recommended_movies = []
    for i in movies_list:
        movie_id = i[0]
        recommended_movies.append(movies.iloc[i[0]].title)
    return recommended_movies

# --- Page Config ---
st.set_page_config(page_title="Movie Recommender", layout="centered")

# --- Custom CSS Styling ---
st.markdown("""
    <style>
        body {
            background-image: url('https://images.unsplash.com/photo-1513160997282-f2a3b77e9f98');
            background-size: cover;
            background-position: center;
            background-attachment: fixed;
            color: #fff;
        }
        .main {
            background-color: rgba(0, 0, 0, 0.7);
            padding: 3rem;
            border-radius: 15px;
            box-shadow: 0 4px 15px rgba(0,0,0,0.3);
            max-width: 900px;
            margin: auto;
        }
        .title {
            color: #FFD700;
            font-size: 3rem;
            font-weight: bold;
            text-align: center;
            margin-bottom: 2rem;
            text-shadow: 2px 2px 5px #000;
        }
        .selectbox-label {
            font-weight: bold;
            color: #FFF;
            margin-bottom: 1rem;
            font-size: 1.2rem;
        }
        .stSelectbox {
            background-color: rgba(255, 255, 255, 0.1);
            border: 2px solid #FFD700;
            color: #FFD700;
            padding: 0.5rem;
            border-radius: 10px;
            font-size: 1rem;
        }
        .stButton>button {
            background-color: #FF4500;
            color: white;
            padding: 1em 2em;
            font-size: 1.1rem;
            border-radius: 12px;
            border: none;
            cursor: pointer;
            transition: all 0.3s ease;
            font-weight: 600;
        }
        .stButton>button:hover {
            background-color: #FF6347;
            transform: scale(1.05);
        }
        .movie-title {
            font-size: 1.3rem;
            color: #FFD700;
            background-color: rgba(0, 0, 0, 0.8);
            padding: 1rem;
            border-radius: 12px;
            margin-bottom: 1rem;
            box-shadow: 0 4px 10px rgba(0,0,0,0.3);
        }
        .movie-title:hover {
            background-color: rgba(0, 0, 0, 0.9);
            box-shadow: 0 6px 15px rgba(255, 255, 255, 0.2);
        }
    </style>
""", unsafe_allow_html=True)

# --- Main Content ---
st.markdown('<div class="main">', unsafe_allow_html=True)
st.markdown('<div class="title">🎬 Movie Recommender System</div>', unsafe_allow_html=True)

selected_movie_name = st.selectbox(
    "Select a Movie You Like:",
    movies['title'].values
)

if st.button('Recommend'):
    recommendations = recommend(selected_movie_name)
    st.markdown("### 🎥 Recommended Movies:")
    for movie in recommendations:
        st.markdown(f"<div class='movie-title'>{movie}</div>", unsafe_allow_html=True)

st.markdown('</div>', unsafe_allow_html=True)









