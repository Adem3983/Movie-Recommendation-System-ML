# 🎬 CineMatch AI - Movie Recommendation System

A Machine Learning-powered Movie Recommendation System that suggests movies similar to the user's favorite film using Content-Based Filtering.

Built with Python, Scikit-Learn, Streamlit, TF-IDF Vectorization, and Cosine Similarity.

---

## 🚀 Live Features

✅ Movie Recommendation Engine

✅ Content-Based Filtering

✅ TF-IDF Vectorization

✅ Cosine Similarity Matching

✅ Interactive Streamlit Web Application

✅ Netflix-Inspired Dark Theme

✅ Movie Posters via TMDB API

✅ Similarity Score Visualization

✅ Recommendation Strength Indicator

✅ Genre Information

✅ Popular Genre Analytics Dashboard

---

## 📸 Application Preview

The application allows users to:

1. Search for a movie
2. Generate personalized recommendations
3. View movie posters
4. Explore similarity scores
5. Discover movies with similar genres, cast, directors, and keywords

---

## 🧠 Machine Learning Approach

This project uses a **Content-Based Recommendation System**.

The recommendation model analyzes several movie attributes:

* Genres
* Keywords
* Tagline
* Cast
* Director

These features are combined into a single textual representation.

### Feature Engineering

```python
combined_features = (
    genres +
    keywords +
    tagline +
    cast +
    director
)
```

### TF-IDF Vectorization

Textual features are converted into numerical vectors using:

```python
TfidfVectorizer()
```

This transforms movie descriptions into machine-readable feature vectors.

### Cosine Similarity

The similarity between movies is calculated using:

```python
cosine_similarity()
```

Movies with the highest similarity scores are recommended to the user.

---

## 🏗 Project Architecture

```text
MovieRecommendationSystem/
│
├── app.py
├── poster.py
├── movies.csv
├── similarity.pkl
├── README.md
└── .gitignore
```

---

## 📊 Dataset

Dataset: TMDB Movie Dataset

Total Movies: 4,803+

Features Used:

* Title
* Genres
* Keywords
* Tagline
* Cast
* Director

---

## 🖥 Technologies Used

### Machine Learning

* Python
* Pandas
* NumPy
* Scikit-Learn

### Recommendation System

* TF-IDF Vectorizer
* Cosine Similarity

### Web Application

* Streamlit

### External API

* TMDB API

### Data Visualization

* Streamlit Charts

---

## ⚙ Installation

### Clone Repository

```bash
git clone https://github.com/Adem3983/CineMatch-AI.git
cd CineMatch-AI
```

### Run Application

```bash
python -m streamlit run app.py
```

---

## 🔑 TMDB API Setup

Create a free TMDB account:

https://developer.themoviedb.org

Generate an API key and update:

```python
API_KEY = "YOUR_TMDB_API_KEY"
```

inside:

```text
poster.py
```

---

## 📈 Future Improvements

* Hybrid Recommendation System
* Collaborative Filtering
* User Authentication
* Favorite Movies List
* Watchlist Feature
* AI-Powered Recommendation Explanations
* Trending Movies Section
* Top Rated Movies Section
* Movie Trailers Integration
* Streamlit Cloud Deployment

---

## 🎯 Learning Outcomes

Through this project I gained practical experience with:

* Data Preprocessing
* Feature Engineering
* Natural Language Processing
* Recommendation Systems
* Similarity Metrics
* Machine Learning Pipelines
* Streamlit Deployment
* API Integration
* Git & GitHub

---

## 👨‍💻 Author

Adem Fathalli

Aspiring Data Scientist & Machine Learning Engineer

LinkedIn: Adem Fathalli

GitHub: Adem3983

---

## ⭐ Support

If you found this project useful, consider giving it a star on GitHub.
