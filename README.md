# 🎬 CinemaMatch AI

### AI-Powered Content-Based Movie Recommendation System

CinemaMatch AI is a machine-learning-based movie recommendation system that recommends movies similar to a movie selected by the user.

The system analyzes movie **plot/overview, genres, keywords, cast, and director** to identify movies with similar content.

---

## 🚀 Live Demo

🔗 **Live Application:**  
[https://cinematch-ai-vaishus.streamlit.app/]



---

## 📌 Project Overview

Finding a movie to watch can be difficult when there are thousands of options available.

CinemaMatch AI solves this problem using a **content-based recommendation approach**.

The system takes a movie selected by the user and compares its content features with other movies in the dataset. It then recommends the movies with the highest similarity scores.

---

## ✨ Features

- 🎬 Movie recommendation based on content similarity
- 🔎 Search/select from thousands of movies
- 🎭 Genre-based filtering
- 🧠 AI-powered content-based recommendations
- 📖 Uses movie plot/overview information
- 🏷️ Uses genres and keywords
- 🎭 Uses top cast members
- 🎬 Uses movie director
- 📊 Cosine similarity-based recommendation
- 🌐 Interactive Streamlit web interface
- 🎨 Modern dark-themed UI
- 📱 User-friendly movie discovery experience

---

## 🧠 How It Works

CinemaMatch AI follows these main steps:

### 1. Data Collection

The project uses the TMDB 5000 Movies and Credits datasets.

The datasets contain information such as:

- Movie title
- Movie overview
- Genres
- Keywords
- Cast
- Crew

### 2. Data Preprocessing

The movie information is cleaned and transformed into useful features.

The system:

- Converts JSON-like fields into Python lists
- Extracts genres
- Extracts keywords
- Selects the top 3 cast members
- Extracts the director
- Splits movie overviews into words
- Removes spaces from names
- Converts text to lowercase

### 3. Tag Creation

The important movie information is combined into a single `tags` field.

The tags contain information from:

```text
Overview
+
Genres
+
Keywords
+
Cast
+
Director
