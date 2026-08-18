import streamlit as st
import pickle
from html import escape


# =========================================================
# PAGE CONFIG
# =========================================================

st.set_page_config(
    page_title="CinemaMatch AI",
    page_icon="🎬",
    layout="wide",
    initial_sidebar_state="expanded"
)


# =========================================================
# LOAD MODEL
# =========================================================

@st.cache_resource
def load_data():

    with open("movie_list.pkl", "rb") as file:
        movies = pickle.load(file)

    with open("similarity.pkl", "rb") as file:
        similarity = pickle.load(file)

    return movies, similarity


movies, similarity = load_data()


# =========================================================
# HTML HELPERS
# =========================================================

def render_html(content):
    """
    Render HTML safely without Markdown treating
    indented HTML as a code block.
    """

    cleaned = "\n".join(
        line.strip()
        for line in content.splitlines()
        if line.strip()
    )

    st.markdown(
        cleaned,
        unsafe_allow_html=True
    )


def render_sidebar_html(content):
    """
    Render HTML inside Streamlit sidebar.
    """

    cleaned = "\n".join(
        line.strip()
        for line in content.splitlines()
        if line.strip()
    )

    st.sidebar.markdown(
        cleaned,
        unsafe_allow_html=True
    )


# =========================================================
# PREPARE GENRES
# =========================================================

all_genres = set()

if "genre_names" in movies.columns:

    for genre_string in movies["genre_names"].fillna(""):

        if genre_string:

            for genre in str(genre_string).split(","):

                genre = genre.strip()

                if genre:
                    all_genres.add(genre)


all_genres = sorted(all_genres)


# =========================================================
# CSS
# =========================================================

st.markdown(
    """
<style>

/* =====================================================
   GLOBAL
   ===================================================== */

.stApp {

    background:
        radial-gradient(
            circle at 85% 5%,
            rgba(124, 58, 237, 0.20),
            transparent 30%
        ),
        radial-gradient(
            circle at 10% 90%,
            rgba(236, 72, 153, 0.10),
            transparent 30%
        ),
        #080810;

    color: white;
}


/* Hide Streamlit default UI */

#MainMenu {
    visibility: hidden;
}

footer {
    visibility: hidden;
}

header {
    background: transparent !important;
}


/* =====================================================
   SIDEBAR
   ===================================================== */

section[data-testid="stSidebar"] {

    background:
        linear-gradient(
            180deg,
            #11111d,
            #080810
        );

    border-right:
        1px solid rgba(255,255,255,0.08);
}


.sidebar-logo {

    font-size: 25px;
    font-weight: 900;
    color: white;
    margin-bottom: 5px;
}


.sidebar-subtitle {

    color: #9999aa;
    font-size: 13px;
    margin-bottom: 25px;
}


.sidebar-heading {

    color: #dedee8;
    font-size: 14px;
    font-weight: 800;
    margin-bottom: 10px;
}


.sidebar-description {

    color: #858595;
    font-size: 12px;
    line-height: 1.6;
    margin-bottom: 20px;
}


.sidebar-stat {

    background:
        linear-gradient(
            145deg,
            rgba(255,255,255,0.07),
            rgba(255,255,255,0.025)
        );

    border:
        1px solid rgba(255,255,255,0.08);

    border-radius: 15px;

    padding: 15px;

    margin-top: 12px;
}


.sidebar-stat-number {

    font-size: 24px;
    font-weight: 900;
    color: white;
}


.sidebar-stat-label {

    color: #888898;
    font-size: 11px;
    margin-top: 3px;
}


/* =====================================================
   HERO
   ===================================================== */

.hero {

    padding: 48px 45px;

    border-radius: 28px;

    background:
        radial-gradient(
            circle at 85% 20%,
            rgba(236,72,153,0.30),
            transparent 34%
        ),
        radial-gradient(
            circle at 20% 80%,
            rgba(124,58,237,0.28),
            transparent 35%
        ),
        linear-gradient(
            135deg,
            rgba(124,58,237,0.25),
            rgba(28,28,43,0.95)
        );

    border:
        1px solid rgba(255,255,255,0.10);

    box-shadow:
        0 25px 80px rgba(0,0,0,0.35);

    margin-bottom: 30px;

    position: relative;

    overflow: hidden;
}


.hero:after {

    content: "🎬";

    position: absolute;

    right: 60px;
    bottom: -20px;

    font-size: 150px;

    opacity: 0.07;

    transform: rotate(-12deg);
}


.hero-badge {

    display: inline-block;

    padding: 7px 14px;

    border-radius: 30px;

    background:
        rgba(255,255,255,0.08);

    border:
        1px solid rgba(255,255,255,0.12);

    color: #d8b4fe;

    font-size: 11px;

    font-weight: 800;

    letter-spacing: 1px;

    margin-bottom: 17px;
}


.hero-title {

    font-size: 52px;

    line-height: 1.05;

    font-weight: 900;

    margin-bottom: 15px;

    background:
        linear-gradient(
            90deg,
            #ffffff,
            #d8b4fe,
            #f9a8d4
        );

    -webkit-background-clip: text;

    -webkit-text-fill-color: transparent;
}


.hero-description {

    color: #b8b8c8;

    font-size: 16px;

    max-width: 700px;

    line-height: 1.7;
}


/* =====================================================
   STATISTICS
   ===================================================== */

.stat-card {

    background:
        linear-gradient(
            145deg,
            rgba(255,255,255,0.07),
            rgba(255,255,255,0.025)
        );

    border:
        1px solid rgba(255,255,255,0.08);

    border-radius: 18px;

    padding: 20px;

    min-height: 105px;

    box-shadow:
        0 12px 35px rgba(0,0,0,0.20);
}


.stat-icon {

    font-size: 24px;
    margin-bottom: 5px;
}


.stat-number {

    font-size: 25px;
    font-weight: 900;
    color: white;
}


.stat-label {

    color: #898998;
    font-size: 10px;
    margin-top: 3px;
    letter-spacing: 0.5px;
}


/* =====================================================
   SECTION
   ===================================================== */

.section-title {

    font-size: 28px;

    font-weight: 900;

    color: white;

    margin-top: 32px;

    margin-bottom: 5px;
}


.section-subtitle {

    color: #9292a2;

    font-size: 14px;

    margin-bottom: 18px;
}


/* =====================================================
   SELECTED MOVIE
   ===================================================== */

.selected-card {

    background:
        linear-gradient(
            135deg,
            rgba(124,58,237,0.15),
            rgba(255,255,255,0.035)
        );

    border:
        1px solid rgba(167,139,250,0.20);

    border-radius: 20px;

    padding: 22px;

    margin-top: 10px;

    box-shadow:
        0 15px 40px rgba(0,0,0,0.20);
}


.selected-label {

    color: #9696a6;

    font-size: 10px;

    font-weight: 800;

    letter-spacing: 1.2px;

    margin-bottom: 6px;
}


.selected-title {

    color: white;

    font-size: 27px;

    font-weight: 900;

    margin-bottom: 12px;
}


.genre-pill {

    display: inline-block;

    padding: 6px 11px;

    margin: 3px 5px 3px 0;

    border-radius: 20px;

    background:
        rgba(139,92,246,0.15);

    border:
        1px solid rgba(139,92,246,0.25);

    color: #d8b4fe;

    font-size: 11px;

    font-weight: 700;
}


/* =====================================================
   MOVIE CARDS
   ===================================================== */

.movie-card {

    background:
        linear-gradient(
            160deg,
            rgba(255,255,255,0.075),
            rgba(255,255,255,0.025)
        );

    border:
        1px solid rgba(255,255,255,0.08);

    border-radius: 20px;

    padding: 17px;

    min-height: 330px;

    transition:
        transform 0.25s ease,
        box-shadow 0.25s ease,
        border 0.25s ease;

    box-shadow:
        0 12px 30px rgba(0,0,0,0.22);
}


.movie-card:hover {

    transform: translateY(-8px);

    border:
        1px solid rgba(192,132,252,0.45);

    box-shadow:
        0 22px 55px rgba(124,58,237,0.20);
}


.movie-number {

    color: #a78bfa;

    font-size: 10px;

    font-weight: 900;

    letter-spacing: 1px;

    margin-bottom: 10px;
}


.movie-icon {

    height: 125px;

    border-radius: 15px;

    display: flex;

    align-items: center;

    justify-content: center;

    font-size: 52px;

    background:
        linear-gradient(
            135deg,
            rgba(124,58,237,0.25),
            rgba(236,72,153,0.15)
        );

    border:
        1px solid rgba(255,255,255,0.07);

    margin-bottom: 15px;
}


.movie-title {

    font-size: 17px;

    font-weight: 850;

    color: white;

    min-height: 45px;

    line-height: 1.3;
}


.movie-meta {

    color: #9999a9;

    font-size: 11px;

    line-height: 1.55;

    margin-top: 7px;

    min-height: 36px;
}


.similarity {

    display: inline-block;

    margin-top: 12px;

    padding: 5px 9px;

    border-radius: 20px;

    background:
        rgba(34,197,94,0.11);

    border:
        1px solid rgba(34,197,94,0.15);

    color: #86efac;

    font-size: 10px;

    font-weight: 800;
}


/* =====================================================
   REASON CARDS
   ===================================================== */

.reason-card {

    background:
        rgba(255,255,255,0.035);

    border:
        1px solid rgba(255,255,255,0.07);

    border-radius: 18px;

    padding: 20px;

    min-height: 175px;
}


.reason-icon {

    font-size: 29px;

    margin-bottom: 10px;
}


.reason-title {

    font-size: 16px;

    font-weight: 800;

    margin-bottom: 7px;

    color: white;
}


.reason-text {

    color: #9292a2;

    font-size: 12px;

    line-height: 1.65;
}


/* =====================================================
   BUTTONS
   ===================================================== */

.stButton > button {

    width: 100%;

    min-height: 50px;

    border: none;

    border-radius: 13px;

    font-size: 15px;

    font-weight: 800;

    color: white;

    background:
        linear-gradient(
            90deg,
            #7c3aed,
            #db2777
        );

    transition:
        transform 0.2s ease,
        box-shadow 0.2s ease;
}


.stButton > button:hover {

    transform: translateY(-2px);

    box-shadow:
        0 12px 30px rgba(219,39,119,0.28);
}


/* =====================================================
   FOOTER
   ===================================================== */

.footer {

    text-align: center;

    color: #6e6e7d;

    font-size: 11px;

    margin-top: 60px;

    padding-top: 25px;

    border-top:
        1px solid rgba(255,255,255,0.06);
}


/* =====================================================
   MOBILE
   ===================================================== */

@media (max-width: 900px) {

    .hero-title {
        font-size: 38px;
    }

    .hero {
        padding: 32px 25px;
    }

}

</style>
""",
    unsafe_allow_html=True
)


# =========================================================
# RECOMMENDATION FUNCTION
# =========================================================

def recommend(movie_title):

    matches = movies[
        movies["title"] == movie_title
    ]

    if matches.empty:
        return []

    movie_index = matches.index[0]

    distances = similarity[movie_index]

    movie_list = sorted(
        list(enumerate(distances)),
        key=lambda x: x[1],
        reverse=True
    )[1:6]

    results = []

    for index, score in movie_list:

        movie_data = movies.iloc[index].copy()

        movie_data["similarity_score"] = float(score)

        results.append(movie_data)

    return results


# =========================================================
# SIDEBAR
# =========================================================

render_sidebar_html(
    """
    <div class="sidebar-logo">
    🎬 CinemaMatch
    </div>

    <div class="sidebar-subtitle">
    AI-powered movie discovery
    </div>

    <div class="sidebar-description">
    Choose a movie and let AI discover movies
    with similar stories, genres, keywords,
    cast and directors.
    </div>
    """
)


st.sidebar.markdown("---")


render_sidebar_html(
    """
    <div class="sidebar-heading">
    🎭 Explore by Genre
    </div>
    """
)


genre_options = ["All Genres"] + all_genres


selected_genre = st.sidebar.selectbox(
    "Genre",
    genre_options,
    label_visibility="collapsed"
)


# =========================================================
# FILTER MOVIES
# =========================================================

if selected_genre == "All Genres":

    available_movies = movies

else:

    available_movies = movies[
        movies["genre_names"]
        .fillna("")
        .str.contains(
            selected_genre,
            case=False,
            na=False
        )
    ]


st.sidebar.markdown("---")


# Sidebar statistics

render_sidebar_html(
    f"""
    <div class="sidebar-stat">
    <div class="sidebar-stat-number">
    {len(movies):,}
    </div>
    <div class="sidebar-stat-label">
    Movies in database
    </div>
    </div>
    """
)


render_sidebar_html(
    f"""
    <div class="sidebar-stat">
    <div class="sidebar-stat-number">
    {len(all_genres)}
    </div>
    <div class="sidebar-stat-label">
    Genres available
    </div>
    </div>
    """
)


# =========================================================
# HERO
# =========================================================

render_html(
    """
    <div class="hero">
    <div class="hero-badge">
    ✨ AI-POWERED MOVIE DISCOVERY
    </div>

    <div class="hero-title">
    Find your next<br>
    favorite movie.
    </div>

    <div class="hero-description">
    CinemaMatch AI analyzes movie plots, genres,
    keywords, cast and directors to discover
    movies that match your taste.
    </div>
    </div>
    """
)


# =========================================================
# STATISTICS
# =========================================================

stat1, stat2, stat3 = st.columns(3)


with stat1:

    render_html(
        f"""
        <div class="stat-card">
        <div class="stat-icon">🎬</div>
        <div class="stat-number">{len(movies):,}</div>
        <div class="stat-label">MOVIES ANALYZED</div>
        </div>
        """
    )


with stat2:

    render_html(
        f"""
        <div class="stat-card">
        <div class="stat-icon">🎭</div>
        <div class="stat-number">{len(all_genres)}</div>
        <div class="stat-label">GENRES AVAILABLE</div>
        </div>
        """
    )


with stat3:

    render_html(
        """
        <div class="stat-card">
        <div class="stat-icon">🤖</div>
        <div class="stat-number">AI</div>
        <div class="stat-label">CONTENT-BASED RECOMMENDATIONS</div>
        </div>
        """
    )


# =========================================================
# MOVIE SELECTION
# =========================================================

render_html(
    """
    <div class="section-title">
    🔎 Choose a movie
    </div>

    <div class="section-subtitle">
    Pick a movie you already love and discover similar movies.
    </div>
    """
)


movie_options = sorted(
    available_movies["title"]
    .dropna()
    .unique()
    .tolist()
)


if not movie_options:

    st.warning(
        "No movies found for this genre."
    )

    st.stop()


selected_movie = st.selectbox(
    "Select a movie",
    movie_options,
    label_visibility="collapsed"
)


# =========================================================
# SELECTED MOVIE INFORMATION
# =========================================================

selected_rows = movies[
    movies["title"] == selected_movie
]


if not selected_rows.empty:

    selected_data = selected_rows.iloc[0]

    selected_genres = str(
        selected_data.get(
            "genre_names",
            ""
        )
    )

else:

    selected_genres = ""


genre_html = ""

for genre in selected_genres.split(","):

    genre = genre.strip()

    if genre:

        genre_html += (
            f'<span class="genre-pill">'
            f'{escape(genre)}'
            f'</span>'
        )


render_html(
    f"""
    <div class="selected-card">
    <div class="selected-label">
    YOUR SELECTION
    </div>

    <div class="selected-title">
    🎬 {escape(selected_movie)}
    </div>

    <div>
    {genre_html}
    </div>
    </div>
    """
)


# =========================================================
# RECOMMEND BUTTON
# =========================================================

st.markdown("")


if st.button(
    "✨ Find My Perfect Matches",
    type="primary"
):

    recommendations = recommend(
        selected_movie
    )

    st.session_state["recommendations"] = recommendations
    st.session_state["recommended_for"] = selected_movie


# =========================================================
# SHOW RECOMMENDATIONS
# =========================================================

if "recommendations" in st.session_state:

    recommendations = st.session_state["recommendations"]

    recommended_for = st.session_state["recommended_for"]


    # -----------------------------------------------------
    # HEADER
    # -----------------------------------------------------

    render_html(
        f"""
        <div class="section-title">
        🎯 Your personalized matches
        </div>

        <div class="section-subtitle">
        Movies with the strongest content similarity
        to <b>{escape(recommended_for)}</b>.
        </div>
        """
    )


    # -----------------------------------------------------
    # MOVIE CARDS
    # -----------------------------------------------------

    columns = st.columns(
        5,
        gap="medium"
    )


    icons = [
        "🎬",
        "🍿",
        "🎞️",
        "🎥",
        "⭐"
    ]


    for position, movie in enumerate(
        recommendations
    ):

        with columns[position]:

            title = str(
                movie["title"]
            )

            genre_text = str(
                movie.get(
                    "genre_names",
                    "Movie"
                )
            )


            score = float(
                movie["similarity_score"]
            )


            percentage = round(
                score * 100
            )


            percentage = max(
                1,
                min(
                    percentage,
                    99
                )
            )


            render_html(
                f"""
                <div class="movie-card">

                <div class="movie-number">
                #{position + 1} MATCH
                </div>

                <div class="movie-icon">
                {icons[position]}
                </div>

                <div class="movie-title">
                {escape(title)}
                </div>

                <div class="movie-meta">
                🎭 {escape(genre_text)}
                </div>

                <div class="similarity">
                ✨ {percentage}% MATCH
                </div>

                </div>
                """
            )


    # =====================================================
    # WHY THESE MOVIES?
    # =====================================================

    render_html(
        """
        <div class="section-title">
        🧠 Why these recommendations?
        </div>

        <div class="section-subtitle">
        CinemaMatch compares multiple movie characteristics
        to determine content similarity.
        </div>
        """
    )


    reason1, reason2, reason3 = st.columns(
        3,
        gap="medium"
    )


    with reason1:

        render_html(
            """
            <div class="reason-card">

            <div class="reason-icon">
            📝
            </div>

            <div class="reason-title">
            Story & Overview
            </div>

            <div class="reason-text">
            Movie plot information is converted into
            numerical features so movies with similar
            stories can be discovered.
            </div>

            </div>
            """
        )


    with reason2:

        render_html(
            """
            <div class="reason-card">

            <div class="reason-icon">
            🎭
            </div>

            <div class="reason-title">
            Genres & Keywords
            </div>

            <div class="reason-text">
            Genres and important keywords help the model
            identify movies with similar themes,
            concepts and characteristics.
            </div>

            </div>
            """
        )


    with reason3:

        render_html(
            """
            <div class="reason-card">

            <div class="reason-icon">
            🎬
            </div>

            <div class="reason-title">
            Cast & Director
            </div>

            <div class="reason-text">
            The top cast members and director are included
            in the movie profile to improve similarity.
            </div>

            </div>
            """
        )


# =========================================================
# FOOTER
# =========================================================

render_html(
    """
    <div class="footer">
    🎬 <b>CinemaMatch AI</b>
    &nbsp;•&nbsp;
    Content-Based Movie Recommendation System

    <br><br>

    Built with Python • Pandas • Scikit-learn • Streamlit
    </div>
    """
)