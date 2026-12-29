#import libraries and merged the both dataset
import pandas as pd
movies=pd.read_csv("tmdb_5000_movies.csv")
credits=pd.read_csv("tmdb_5000_credits.csv")
movies=movies.merge(credits,on="title")

#only selecting important column

movies=movies[["movie_id","title","overview","genres","keywords","cast","crew"]]

#remove empty and duplicate columns and reset the index

movies=movies.dropna()
movies=movies.drop_duplicates()
movies=movies.reset_index(drop=True)

#converting strings into lists part of data preprocessing

import ast

def names(text):
    return [d["name"] for d in ast.literal_eval(text)]

def directors(text):
    return [d["name"] for d in ast.literal_eval(text) if d["job"] == "Director"]

movies["genres"] = movies["genres"].apply(names)
movies["keywords"] = movies["keywords"].apply(names)
movies["cast"] = movies["cast"].apply(lambda x: names(x)[:3])
movies["crew"] = movies["crew"].apply(directors)

#spliting the overview and and removing spaces between names merged all the columns in a single column
#data preprocessing

movies["overview"]=movies["overview"].apply(lambda x : x.split())
for col in ["genres","keywords","cast","crew"]:
    movies[col]=movies[col].apply(lambda x: [i.replace(" ","")for i in x])
movies["tags"]=(movies["overview"]+movies["genres"]+movies["keywords"]+movies["cast"]+movies["crew"])

#converting to lower case and converting similar words into a same word such as loving as love 


from nltk.stem.porter import PorterStemmer
ps=PorterStemmer()
movies["tags"]=movies["tags"].apply(lambda x: " ".join(x).lower())
movies["tags"]=movies["tags"].apply(lambda x:" ".join(ps.stem(w) for w in x.split()))

#selcting max 5000 unique words for finding similarity and convert th words into numeric sparse matrix then convert into numpy array
from sklearn.feature_extraction.text import (CountVectorizer)
cv=CountVectorizer(max_features=5000,stop_words="english")
vectors=cv.fit_transform(movies["tags"]).toarray()


#creating similarity matrix using the vector table

from sklearn.metrics.pairwise import cosine_similarity
similarity=cosine_similarity(vectors)

#creating pkl file for similarity and movies so we dont need to execute this code multiple times

import pickle

with open("movies.pkl", "wb") as f:
    pickle.dump(movies, f)

with open("similarity.pkl", "wb") as f:
    pickle.dump(similarity, f)