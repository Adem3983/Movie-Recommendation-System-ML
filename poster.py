import requests

API_KEY = "YOUR_TMDB_API_KEY" # Replace with your actual TMDB API key


def fetch_poster(movie_name):

    try:

        url = (
            f"https://api.themoviedb.org/3/search/movie"
            f"?api_key={API_KEY}"
            f"&query={movie_name}"
        )

        data = requests.get(url).json()

        if len(data["results"]) > 0:

            poster_path = data["results"][0]["poster_path"]

            if poster_path:

                return (
                    "https://image.tmdb.org/t/p/w500"
                    + poster_path
                )

        return None

    except Exception:
        return None