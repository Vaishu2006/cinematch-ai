# 🎬 CinemaMatch AI

> **AI-Powered Content-Based Movie Recommendation System**

CinemaMatch AI is an interactive movie recommendation web application
that helps users discover movies similar to a movie they already enjoy.

Instead of relying on user ratings or collaborative filtering,
CinemaMatch analyzes the **content and characteristics of movies** ---
including plot/overview, genres, keywords, cast, and director --- and
uses **Natural Language Processing (NLP)** and **cosine similarity** to
identify the closest matches.

The project combines a machine-learning recommendation pipeline with a
polished **Streamlit** interface designed to make the recommendation
process simple, visual, and recruiter/demo friendly.

------------------------------------------------------------------------

## 🌐 Live Demo

🚀 **Live Application:** `https://cinematch-ai-vaishus.streamlit.app/`

> After deploying the project, replace the placeholder above with your
> actual Streamlit Cloud URL.

### 💻 Source Code

🔗 **GitHub Repository:** https://github.com/Vaishu2006/cinematch-ai

------------------------------------------------------------------------

## ✨ Why CinemaMatch AI?

Finding a movie to watch can be difficult when there are thousands of
choices.

CinemaMatch AI solves this by allowing a user to:

-   🎬 Select a movie they already like
-   🎭 Explore movies by genre
-   🧠 Generate personalized content-based recommendations
-   📊 See how strongly each recommended movie matches the selected
    movie
-   🔍 Understand why the recommendation engine considers movies similar
-   ⚡ Get recommendations through a simple interactive web interface

The project demonstrates how **data preprocessing + NLP + machine
learning + similarity search + web application development** can be
combined into a complete end-to-end ML application.

------------------------------------------------------------------------

# 🚀 Key Features

### 🎯 1. Content-Based Movie Recommendations

Select a movie and CinemaMatch finds movies with similar content.

The recommendation engine considers:

-   📝 Movie overview
-   🎭 Genres
-   🔑 Keywords
-   👥 Top cast members
-   🎬 Director

These characteristics are combined into a single representation called
**tags**.

------------------------------------------------------------------------

### 🧠 2. NLP-Based Text Processing

The movie information is transformed into text features using:

-   Tokenization through text splitting
-   Lowercasing
-   Removal of spaces from names/entities
-   English stop-word removal
-   Porter Stemming
-   Bag-of-Words vectorization

This converts movie descriptions into numerical representations that a
similarity algorithm can compare.

------------------------------------------------------------------------

### 📐 3. Cosine Similarity

CinemaMatch uses **cosine similarity** to measure how close two movie
vectors are.

Conceptually:

``` text
Movie A → Vector
Movie B → Vector
           ↓
   Cosine Similarity
           ↓
Similarity Score
```

A higher similarity score means the movies have more similar content
according to the features used by the model.

------------------------------------------------------------------------

### 🎭 4. Genre Exploration

Users can filter the movie experience by genre through the Streamlit
sidebar.

The application currently works with the genres available in the TMDB
5000 dataset.

------------------------------------------------------------------------

### 📊 5. Interactive Recommendation Dashboard

The application includes:

-   🎬 Movie selection
-   🎭 Genre filtering
-   📈 Dataset statistics
-   💡 Recommendation explanation
-   🏆 Ranked recommendation cards
-   📊 Similarity/match indicators
-   🌌 Modern dark-themed UI

------------------------------------------------------------------------

### 💡 6. Explainable Recommendations

CinemaMatch does not simply display movie names.

The application also explains the major information used by the
recommendation engine:

**Story & Overview** \> Movie plot information contributes to
identifying movies with similar stories and themes.

**Genres & Keywords** \> Genres and keywords help identify similar
concepts, themes, and characteristics.

**Cast & Director** \> Important cast members and the director are
included to improve content similarity.

This makes the project easier to demonstrate during interviews because
the recommendation process is understandable rather than being treated
as a black box.

------------------------------------------------------------------------

# 🏗️ System Architecture

``` text
                 ┌─────────────────────────┐
                 │     TMDB Movie Data     │
                 │  Movies + Credits CSV   │
                 └────────────┬────────────┘
                              │
                              ▼
                 ┌─────────────────────────┐
                 │    Data Preprocessing   │
                 │                         │
                 │ • Genres                │
                 │ • Keywords              │
                 │ • Overview              │
                 │ • Cast                  │
                 │ • Director              │
                 └────────────┬────────────┘
                              │
                              ▼
                 ┌─────────────────────────┐
                 │      Tag Creation       │
                 │                         │
                 │  Combine movie features │
                 │  into one text field    │
                 └────────────┬────────────┘
                              │
                              ▼
                 ┌─────────────────────────┐
                 │       NLP Pipeline      │
                 │                         │
                 │ • Lowercasing           │
                 │ • Stop-word removal     │
                 │ • Porter Stemming       │
                 └────────────┬────────────┘
                              │
                              ▼
                 ┌─────────────────────────┐
                 │    CountVectorizer      │
                 │                         │
                 │   Text → Feature Vector │
                 └────────────┬────────────┘
                              │
                              ▼
                 ┌─────────────────────────┐
                 │   Cosine Similarity     │
                 │                         │
                 │ Compare all movie pairs │
                 └────────────┬────────────┘
                              │
                              ▼
                 ┌─────────────────────────┐
                 │   Recommendation Model  │
                 │                         │
                 │ Rank most similar films │
                 └────────────┬────────────┘
                              │
                              ▼
                 ┌─────────────────────────┐
                 │     Streamlit App       │
                 │                         │
                 │ Interactive UI + Results│
                 └─────────────────────────┘
```

------------------------------------------------------------------------

# 🔄 Recommendation Process

The complete recommendation pipeline works as follows:

### Step 1 --- Load the Dataset

Two TMDB CSV files are loaded:

``` text
tmdb_5000_movies.csv
tmdb_5000_credits.csv
```

The movie and credit information is merged using the movie title.

------------------------------------------------------------------------

### Step 2 --- Select Relevant Features

The model extracts:

``` text
movie_id
title
overview
genres
keywords
cast
crew
```

These features contain the information required for content-based
recommendation.

------------------------------------------------------------------------

### Step 3 --- Convert Structured Data

TMDB stores fields such as genres, keywords, cast, and crew in string
representations of Python lists/dictionaries.

`ast.literal_eval()` is used to convert these strings into Python
structures.

The application then extracts the relevant names.

------------------------------------------------------------------------

### Step 4 --- Extract Important Cast and Director Information

The preprocessing pipeline keeps:

-   Top 3 cast members
-   Director

This reduces unnecessary information while retaining important movie
characteristics.

------------------------------------------------------------------------

### Step 5 --- Create Movie Tags

The application combines:

``` text
Overview
+
Genres
+
Keywords
+
Cast
+
Director
```

into one text representation.

Example:

``` text
action adventure space hero alien jamescameron...
```

This combined representation becomes the basis for similarity
calculation.

------------------------------------------------------------------------

### Step 6 --- Apply NLP Processing

The tags are:

1.  Converted to lowercase
2.  Tokenized
3.  Stemmed using PorterStemmer

Example:

``` text
running
runs
runner
```

can be reduced to a common stem representation.

------------------------------------------------------------------------

### Step 7 --- Convert Text to Vectors

`CountVectorizer` converts the processed text into numerical vectors.

``` text
Movie text
    ↓
CountVectorizer
    ↓
Numerical feature vector
```

The project limits the vocabulary to the most relevant 5,000 features.

------------------------------------------------------------------------

### Step 8 --- Calculate Similarity

Cosine similarity is calculated between movie vectors.

``` text
similarity = cosine_similarity(vectors)
```

This produces a similarity matrix containing the similarity between
movies.

------------------------------------------------------------------------

### Step 9 --- Rank Recommendations

When the user selects a movie:

``` text
Selected Movie
      ↓
Find its vector
      ↓
Compare with all movies
      ↓
Sort by similarity score
      ↓
Remove the selected movie
      ↓
Return top matches
```

The application displays the strongest matches as recommendations.

------------------------------------------------------------------------

# 🧪 Example

Suppose the user selects:

``` text
16 to Life
```

CinemaMatch analyzes its content profile and returns movies with the
strongest similarity according to the trained content representation.

The interface then presents the recommendations as ranked cards.

------------------------------------------------------------------------

# 🛠️ Tech Stack

  Technology        Purpose
  ----------------- --------------------------------------
  🐍 Python         Core programming language
  🐼 Pandas         Data loading and preprocessing
  🔢 NumPy          Numerical operations
  🤖 Scikit-learn   Vectorization and cosine similarity
  🧠 NLTK           NLP and Porter stemming
  🎨 Streamlit      Interactive web application
  📦 Pickle         Saving processed recommendation data
  📊 TMDB Dataset   Movie and credits information
  🔧 Git & GitHub   Version control and project hosting

------------------------------------------------------------------------

# 📁 Project Structure

``` text
cinematch-ai/
│
├── 📂 assets/
│
├── 📂 data/
│   ├── tmdb_5000_movies.csv
│   └── tmdb_5000_credits.csv
│
├── 📂 notebooks/
│
├── 📂 screenshots/
│
├── 📄 app.py
├── 📄 recommendation.py
├── 📄 movie_list.pkl
├── 📄 similarity.pkl
├── 📄 requirements.txt
├── 📄 README.md
└── 📄 .gitattributes
```

### Important files

**`recommendation.py`**

Contains the machine-learning preprocessing and recommendation pipeline.

**`app.py`**

Contains the Streamlit user interface and connects the saved
recommendation data to the application.

**`movie_list.pkl`**

Stores the processed movie information used by the application.

**`similarity.pkl`**

Stores the precomputed cosine similarity matrix.

**`requirements.txt`**

Contains the Python dependencies required to run the application.

------------------------------------------------------------------------

# ⚙️ How to Run Locally

## 1. Clone the repository

``` bash
git clone https://github.com/Vaishu2006/cinematch-ai.git
```

``` bash
cd cinematch-ai
```

------------------------------------------------------------------------

## 2. Create a virtual environment

### Windows

``` bash
python -m venv venv
```

Activate it:

``` bash
venv\Scripts\activate
```

------------------------------------------------------------------------

## 3. Install dependencies

``` bash
pip install -r requirements.txt
```

------------------------------------------------------------------------

## 4. Run the Streamlit application

``` bash
streamlit run app.py
```

The application will open in the browser, usually at:

``` text
http://localhost:8501
```

------------------------------------------------------------------------

# 📦 Model/Data Generation

If the recommendation files need to be regenerated after changing the
dataset or recommendation logic:

``` bash
python recommendation.py
```

This generates:

``` text
movie_list.pkl
similarity.pkl
```

The Streamlit application then uses these precomputed files.

------------------------------------------------------------------------

# 🌐 Deployment

CinemaMatch AI can be deployed using **Streamlit Community Cloud**.

### Deployment flow

``` text
GitHub Repository
       ↓
Connect Repository
       ↓
Select app.py
       ↓
Install requirements.txt
       ↓
Build Application
       ↓
Live Streamlit Application
```

After deployment, add the generated URL near the top of this README:

``` text
🚀 Live Demo: https://your-app-name.streamlit.app
```

### Important deployment files

Make sure the repository contains:

``` text
app.py
requirements.txt
movie_list.pkl
similarity.pkl
```

and the required dataset files if the deployed application needs them.

------------------------------------------------------------------------

# 📈 Machine Learning Details

## Problem Type

**Content-Based Recommender System**

## Main NLP Technique

**Bag-of-Words**

## Vectorization

**CountVectorizer**

## Similarity Metric

**Cosine Similarity**

## Text Normalization

**Porter Stemming**

## Recommendation Strategy

**Top-N similarity ranking**

------------------------------------------------------------------------

# 🧠 Why Content-Based Filtering?

CinemaMatch uses content-based filtering because the recommendation is
based on the characteristics of the movies themselves.

For example:

``` text
Movie A
├── Action
├── Adventure
├── Hero
├── Space
└── Director X

          ↓ similarity

Movie B
├── Action
├── Adventure
├── Space
├── Hero
└── Director X
```

The more similar the content representation, the stronger the
recommendation.

------------------------------------------------------------------------

# 🎨 User Experience

The Streamlit application was designed as more than a basic ML demo.

The interface provides:

-   🌌 Dark cinematic visual theme
-   🎬 Movie-focused branding
-   🎭 Genre exploration
-   🔎 Movie selection
-   ✨ Recommendation call-to-action
-   🏆 Ranked recommendation cards
-   📊 Dataset statistics
-   🧠 Explanation of recommendation logic
-   📱 Responsive layout

The goal is to demonstrate both **machine-learning capability and
application development skills**.

------------------------------------------------------------------------

# 📊 Current Dataset

CinemaMatch is built using the **TMDB 5000 Movie Dataset**, which
contains movie metadata and credits information.

The application currently processes approximately **4,800+ movies**
after preprocessing and removal of incomplete records.

The exact number may vary depending on preprocessing and filtering.

------------------------------------------------------------------------

# ⚠️ Limitations

CinemaMatch is intentionally implemented as a content-based
recommendation system, so it has some limitations:

### 1. No User Personalization History

The system does not currently learn from:

-   Likes
-   Dislikes
-   Watch history
-   User ratings

### 2. Content Dependency

Recommendations depend heavily on the metadata available for each movie.

### 3. Cold Start for New Movies

A completely new movie would require suitable metadata before it can be
represented effectively.

### 4. No Collaborative Filtering

The current version does not compare behavior across multiple users.

------------------------------------------------------------------------

# 🚀 Future Enhancements

Possible future improvements include:

-   🎞️ Movie posters using a movie API
-   ⭐ User ratings and favourites
-   👤 Personalized user profiles
-   ❤️ Watchlist functionality
-   🔥 Trending movie section
-   🔎 Search by movie title
-   🎭 Advanced multi-genre filtering
-   🧩 Hybrid recommendation system


------------------------------------------------------------------------

# 🔐 Data & Privacy

CinemaMatch does not require users to provide personal information for
the core recommendation functionality.

The current application performs recommendations based on movie metadata
rather than collecting a user's private viewing history.

------------------------------------------------------------------------

# 📸 Screenshots

Add screenshots of the deployed application here.

Recommended screenshots:

### 🏠 Home / Discovery

``` text
screenshots/home.png
```

### 🎬 Movie Selection

``` text
screenshots/selection.png
```

### 🎯 Recommendation Results

``` text
screenshots/recommendations.png
```

### 🧠 Recommendation Explanation

``` text
screenshots/explanation.png
```

Example Markdown:

``` markdown
![CinemaMatch Home](screenshots/home.png)

![CinemaMatch Recommendations](screenshots/recommendations.png)
```

------------------------------------------------------------------------

# 💼 Recruiter / Interview Highlights

CinemaMatch AI demonstrates practical experience across the complete ML
application lifecycle:

### Data Engineering

-   CSV ingestion
-   Dataset merging
-   Missing-value handling
-   Structured metadata extraction
-   Feature preparation

### Machine Learning

-   Content-based recommendation
-   Feature engineering
-   Bag-of-Words representation
-   Cosine similarity
-   Top-N ranking

### NLP

-   Text preprocessing
-   Tokenization
-   Stop-word removal
-   Porter stemming

### Software Development

-   Python
-   Modular preprocessing pipeline
-   Serialized model artifacts
-   Streamlit application development

### Deployment & DevOps

-   Git
-   GitHub
-   Dependency management
-   Cloud deployment workflow

------------------------------------------------------------------------

# 🎯 Project Outcome

CinemaMatch AI transforms raw movie metadata into an interactive
recommendation experience.

``` text
Raw Movie Data
      ↓
Data Cleaning
      ↓
Feature Engineering
      ↓
NLP Processing
      ↓
Text Vectorization
      ↓
Cosine Similarity
      ↓
Top-N Recommendations
      ↓
Interactive Streamlit UI
      ↓
Live Web Application
```

This project demonstrates how a traditional machine-learning
recommendation algorithm can be converted into a **complete, usable, and
deployable product**.

------------------------------------------------------------------------

# 👩‍💻 Author

### Vaishnavi

AI & ML Student \| Python \| Machine Learning \| NLP \|

🔗 GitHub: https://github.com/Vaishu2006


## 📌 Project Summary

**CinemaMatch AI** is an end-to-end **content-based movie recommendation
system** built using Python, NLP, Scikit-learn, and Streamlit.

It analyzes movie **overview, genres, keywords, cast, and director**,
converts the combined information into numerical vectors using
**CountVectorizer**, calculates similarity using **cosine similarity**,
and presents the highest-ranked recommendations through an interactive
web application.

> **From movie metadata → machine learning → recommendations →
> interactive UI → deployable application.**

