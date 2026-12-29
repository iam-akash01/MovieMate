
import pickle
from pathlib import Path
from urllib.request import urlretrieve

# Get the project folder location
BASE_DIR = Path(__file__).resolve().parent

# File locations
MOVIES_PATH = BASE_DIR / "movies.pkl"
SIMILARITY_PATH = BASE_DIR / "similarity.pkl"

# GitHub Release download URL
SIMILARITY_URL = "https://github.com/iam-akash01/MovieMate/releases/download/v1.0/similarity.pkl"


# Download similarity.pkl if it doesn't exist
if not SIMILARITY_PATH.exists():
    print("Downloading similarity file...")

    TEMP_PATH = BASE_DIR / "similarity_download.tmp"

    urlretrieve(SIMILARITY_URL, TEMP_PATH)

    TEMP_PATH.replace(SIMILARITY_PATH)

    print("Similarity file downloaded successfully!")


# Load pickle files
with open(MOVIES_PATH, "rb") as f:
    movies = pickle.load(f)

with open(SIMILARITY_PATH, "rb") as f:
    similarity = pickle.load(f)


# Movie recommendation function
def recommend_movies(movie):

    matched = movies[
        movies["title"].str.strip().str.lower() == movie.strip().lower()
    ]

    if matched.empty:
        return []

    index = matched.index[0]

    scores = list(enumerate(similarity[index]))

    scores = sorted(
        scores,
        key=lambda x: x[1],
        reverse=True
    )

    recommendations = []

    for i, score in scores[1:6]:
        recommendations.append(movies.iloc[i].title)

    return recommendations
