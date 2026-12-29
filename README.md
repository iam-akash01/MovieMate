<<<<<<< HEAD

# 🎬 MovieMate - Movie Recommendation System

MovieMate is a content-based movie recommendation system built using Python and Machine Learning. It recommends movies similar to a movie selected by the user.

The system analyzes movie information such as genres, keywords, cast, director, and overview to find movies with similar content.

##  Features

- Search and select movies using a searchable dropdown.
- Get five movie recommendations based on your selected movie.
- Content-based movie recommendation.
- Interactive web interface built with Streamlit.
- Machine Learning using CountVectorizer and Cosine Similarity.

## Technologies Used

- Python
- Streamlit
- Pandas
- NumPy
- Scikit-learn
- NLTK
- Pickle

## How It Works

MovieMate uses a Content-Based Filtering approach.

### 1. Data Preprocessing (`pklcreator.py`)

- Loads the TMDB 5000 Movies and Credits datasets.
- Merges the datasets using movie titles.
- Extracts genres, keywords, cast, director, and overview.
- Combines the extracted information into a single column called `tags`.
- Applies Porter Stemming to normalize words.

### 2. Feature Extraction (`pklcreator.py`)

- Uses CountVectorizer to convert movie tags into numerical vectors.
- Calculates similarity between movies using Cosine Similarity.
- Saves the processed movie titles and similarity matrix as pickle files.

### 3. Recommendation (`recommender.py`)

- Loads `movies.pkl` and `similarity.pkl`.
- Finds the selected movie in the movie dataset.
- Retrieves its similarity scores with other movies.
- Sorts the scores and returns the five most similar movies.

### 4. User Interface (`app.py`)

- Built using Streamlit.
- Allows users to search and select a movie.
- Displays five recommended movies.

## Project Structure


MovieMate/
│
├── app.py              # Streamlit user interface
├── recommender.py      # Movie recommendation logic
├── pklcreator.py       # Data preprocessing and model creation
│
├── movies.pkl          # Processed movie titles
├── similarity.pkl      # Movie similarity matrix
│
├── requirements.txt    # Python dependencies
├── README.md           # Project documentation
└── .gitignore          # Git ignored files


##  Run Locally

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the project folder

```bash
cd MovieMate
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the environment

Windows PowerShell:

```powershell
.venv\Scripts\Activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the application

```bash
streamlit run app.py
```

##  Dataset

This project uses the TMDB 5000 Movies and Credits datasets.

The datasets are used for preprocessing and building the movie recommendation model.

## Future Improvements

- Display movie posters.
- Add movie descriptions and additional details.
- Improve the user interface.
- Explore additional recommendation techniques.

##  Author

**Akash pandey**

GitHub: https://github.com/iam-akash01

LinkedIn: https://www.linkedin.com/in/akash-pandey-4b5816369/


Try MovieMate here: (https://moviemateakash.streamlit.app/)

Discover movies you'll love with AI-powered content-based movie recommendations.
---

⭐ If you find this project interesting, consider giving it a star!
=======
# MovieMate
A content-based movie recommendation system using Python and Machine Learning.
>>>>>>> 4af76804944e1ad6bb9cae0e40d3f095bb785caa
