import pickle
import pandas as pd
movies=pickle.load(open("movies.pkl","rb"))
similarity=pickle.load(open("similarity.pkl","rb"))


def recommend_movies(movie):
    index=movies[movies["title"].str.strip().str.lower()==movie.strip().lower()].index[0]
    scores=list(enumerate(similarity[index]))
    scores=sorted(scores,key=lambda x: x[1], reverse=True)
    recommendations = []
    for i, score in scores[1:6]:
        recommendations.append(movies.iloc[i].title)

    return recommendations