import pandas as pd
import ast
import pickle

from nltk.stem.porter import PorterStemmer
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity


# ==========================
# LOAD DATA
# ==========================

movies = pd.read_csv('data/tmdb_5000_movies.csv')
credits = pd.read_csv('data/tmdb_5000_credits.csv')


# ==========================
# MERGE DATA
# ==========================

movies = movies.merge(credits, on='title')


# ==========================
# SELECT REQUIRED COLUMNS
# ==========================

movies = movies[
    [
        'movie_id',
        'title',
        'overview',
        'genres',
        'keywords',
        'cast',
        'crew'
    ]
]


# ==========================
# REMOVE NULL VALUES
# ==========================

movies.dropna(inplace=True)


# ==========================
# HELPER FUNCTION
# CONVERT GENRES / KEYWORDS
# ==========================

def convert(text):

    L = []

    for i in ast.literal_eval(text):
        L.append(i['name'])

    return L


# ==========================
# HELPER FUNCTION
# GET TOP 3 CAST MEMBERS
# ==========================

def convert_cast(text):

    L = []
    counter = 0

    for i in ast.literal_eval(text):

        if counter < 3:
            L.append(i['name'])
            counter += 1

        else:
            break

    return L


# ==========================
# HELPER FUNCTION
# GET DIRECTOR
# ==========================

def fetch_director(text):

    L = []

    for i in ast.literal_eval(text):

        if i['job'] == 'Director':
            L.append(i['name'])
            break

    return L


# ==========================
# DATA PREPROCESSING
# ==========================

movies['genres'] = movies['genres'].apply(convert)

movies['keywords'] = movies['keywords'].apply(convert)

movies['cast'] = movies['cast'].apply(convert_cast)

movies['crew'] = movies['crew'].apply(fetch_director)

movies['overview'] = movies['overview'].apply(
    lambda x: x.split()
)


# ==========================
# REMOVE SPACES
# ==========================

movies['genres'] = movies['genres'].apply(
    lambda x: [i.replace(" ", "") for i in x]
)

movies['keywords'] = movies['keywords'].apply(
    lambda x: [i.replace(" ", "") for i in x]
)

movies['cast'] = movies['cast'].apply(
    lambda x: [i.replace(" ", "") for i in x]
)

movies['crew'] = movies['crew'].apply(
    lambda x: [i.replace(" ", "") for i in x]
)


# ==========================
# CREATE TAGS
# ==========================

movies['tags'] = (
    movies['overview']
    + movies['genres']
    + movies['keywords']
    + movies['cast']
    + movies['crew']
)


# ==========================
# CREATE FINAL DATAFRAME
# ==========================

new_df = movies[
    [
        'movie_id',
        'title',
        'tags',
        'genres'
    ]
].copy()


# ==========================
# CONVERT TAGS TO STRING
# ==========================

new_df['tags'] = new_df['tags'].apply(
    lambda x: " ".join(x)
)


# ==========================
# CONVERT TO LOWERCASE
# ==========================

new_df['tags'] = new_df['tags'].apply(
    lambda x: x.lower()
)


# ==========================
# CREATE GENRE STRING
# ==========================

new_df['genre_names'] = new_df['genres'].apply(
    lambda x: ", ".join(x)
)


# ==========================
# STEMMING
# ==========================

ps = PorterStemmer()


def stem(text):

    y = []

    for i in text.split():

        y.append(ps.stem(i))

    return " ".join(y)


new_df['tags'] = new_df['tags'].apply(stem)


# ==========================
# VECTORIZATION
# ==========================

cv = CountVectorizer(
    max_features=5000,
    stop_words='english'
)

vectors = cv.fit_transform(
    new_df['tags']
).toarray()

print("Vector Shape:", vectors.shape)


# ==========================
# COSINE SIMILARITY
# ==========================

similarity = cosine_similarity(vectors)

print("Similarity Shape:", similarity.shape)


# ==========================
# RECOMMEND FUNCTION
# ==========================

def recommend(movie):

    # Find movie index

    movie_index = new_df[
        new_df['title'] == movie
    ].index[0]

    # Get similarity scores

    distances = similarity[movie_index]

    # Sort movies by similarity

    movies_list = sorted(
        list(enumerate(distances)),
        reverse=True,
        key=lambda x: x[1]
    )[1:6]

    print(
        f"\nTop Recommendations for {movie}:\n"
    )

    for i in movies_list:

        print(
            new_df.iloc[i[0]]['title']
        )


# ==========================
# TEST
# ==========================

recommend('Avatar')


# ==========================
# SAVE MOVIE DATA
# ==========================

pickle.dump(
    new_df,
    open('movie_list.pkl', 'wb')
)


# ==========================
# SAVE SIMILARITY MATRIX
# ==========================

pickle.dump(
    similarity,
    open('similarity.pkl', 'wb')
)


# ==========================
# SUCCESS MESSAGE
# ==========================

print("\nFiles Saved Successfully!")