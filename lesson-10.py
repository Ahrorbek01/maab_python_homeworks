
# lesson-10.py
# Task 1: Weather API
# Task 2: Movie Recommendation System

import requests
import random

# =========================
# Task 1: Weather API
# =========================

def get_weather(city):
    API_KEY = "YOUR_OPENWEATHER_API_KEY"  # OpenWeather API key
    url = "https://api.openweathermap.org/data/2.5/weather"

    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric"
    }

    response = requests.get(url, params=params)
    data = response.json()

    if response.status_code == 200:
        print("=== Weather Information ===")
        print(f"City: {data['name']}")
        print(f"Temperature: {data['main']['temp']} °C")
        print(f"Humidity: {data['main']['humidity']} %")
        print(f"Weather: {data['weather'][0]['description']}")
    else:
        print("Weather data not found!")


# =========================
# Task 2: Movie Recommendation
# =========================

def recommend_movie(genre_id):
    API_KEY = "YOUR_TMDB_API_KEY"  # TMDB API key
    url = "https://api.themoviedb.org/3/discover/movie"

    params = {
        "api_key": API_KEY,
        "with_genres": genre_id,
        "language": "en-US"
    }

    response = requests.get(url, params=params)
    data = response.json()

    if response.status_code == 200 and data["results"]:
        movie = random.choice(data["results"])
        print("\n=== Movie Recommendation ===")
        print(f"Title: {movie['title']}")
        print(f"Release date: {movie['release_date']}")
        print(f"Rating: {movie['vote_average']}")
    else:
        print("Movie not found!")


# =========================
# Main Program
# =========================

if __name__ == "__main__":
    get_weather("Tashkent")

    print("\nAvailable Genres:")
    print("28 - Action")
    print("35 - Comedy")
    print("18 - Drama")
    print("27 - Horror")
    print("10749 - Romance")

    genre = input("Enter genre ID: ")
    recommend_movie(genre)
