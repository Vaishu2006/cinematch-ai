# 🎬 CinemaMatch AI

## AI-Powered Content-Based Movie Recommendation System

CinemaMatch AI is an interactive machine-learning-based movie recommendation system that helps users discover movies similar to a movie they already enjoy.

The system uses a **Content-Based Filtering** approach. Instead of relying on ratings from other users, it analyzes the characteristics of movies such as:

- Movie overview/story
- Genres
- Keywords
- Top cast members
- Director

These features are combined into a single representation called **movie tags**. The tags are then converted into numerical vectors using **CountVectorizer**, and **Cosine Similarity** is used to identify movies with similar content.

The final recommendations are presented through an interactive **Streamlit web application**.

---

# 🚀 Live Demo

🔗 **Try CinemaMatch AI:**  
[https://cinematch-ai-vaishus.streamlit.app/]

> Replace `YOUR_STREAMLIT_LIVE_LINK` with the actual Streamlit deployment URL after deployment.

---

# 📌 Project Overview

With thousands of movies available across different platforms, finding a movie similar to something you already enjoy can be difficult.

CinemaMatch AI addresses this problem by analyzing the content of movies and finding other movies with similar characteristics.

For example:

```text
User selects:
Avatar

        ↓

System analyzes:
• Overview
• Genres
• Keywords
• Cast
• Director

        ↓

Text preprocessing

        ↓

CountVectorizer

        ↓

Movie feature vectors

        ↓

Cosine Similarity

        ↓

Similarity scores

        ↓

Top 5 similar movies
