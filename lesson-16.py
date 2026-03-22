import pandas as pd
import sqlite3

# -----------------------------
# PART 1: READING FILES
# -----------------------------

# 1. chinook.db
conn = sqlite3.connect("chinook.db")
customers = pd.read_sql_query("SELECT * FROM customers", conn)
print("Customers first 10 rows:")
print(customers.head(10))


# 2. iris.json
iris = pd.read_json("iris.json")
print("\nIris shape:", iris.shape)
print("Iris columns:", iris.columns)


# 3. titanic.xlsx
titanic = pd.read_excel("titanic.xlsx")
print("\nTitanic first 5 rows:")
print(titanic.head())


# 4. flights.parquet
flights = pd.read_parquet("flights.parquet")
print("\nFlights info:")
print(flights.info())


# 5. movie.csv
movies = pd.read_csv("movie.csv")
print("\nRandom 10 movies:")
print(movies.sample(10))


# -----------------------------
# PART 2: EXPLORING DATAFRAMES
# -----------------------------

# 1. iris.json
iris.columns = iris.columns.str.lower()
iris_selected = iris[['sepal_length', 'sepal_width']]
print("\nSelected iris columns:")
print(iris_selected.head())


# 2. titanic.xlsx
age_above_30 = titanic[titanic['Age'] > 30]
print("\nPassengers age > 30:")
print(age_above_30.head())

print("\nMale/Female count:")
print(titanic['Sex'].value_counts())


# 3. flights.parquet
flight_small = flights[['origin', 'dest', 'carrier']]
print("\nFlights selected columns:")
print(flight_small.head())

print("\nUnique destinations:", flights['dest'].nunique())


# 4. movie.csv
long_movies = movies[movies['duration'] > 120]
sorted_movies = long_movies.sort_values(by='director_facebook_likes', ascending=False)

print("\nMovies longer than 120 minutes sorted by likes:")
print(sorted_movies.head())


# -----------------------------
# PART 3: CHALLENGES
# -----------------------------

# Iris statistics
print("\nIris statistics:")
print("Mean:")
print(iris.mean(numeric_only=True))

print("\nMedian:")
print(iris.median(numeric_only=True))

print("\nStandard deviation:")
print(iris.std(numeric_only=True))


# Titanic age statistics
print("\nTitanic age statistics:")
print("Min age:", titanic['Age'].min())
print("Max age:", titanic['Age'].max())
print("Sum of ages:", titanic['Age'].sum())


# Movie analysis
director_likes = movies.groupby('director_name')['director_facebook_likes'].sum()
top_director = director_likes.idxmax()

print("\nDirector with highest total likes:", top_director)

longest_movies = movies.sort_values(by='duration', ascending=False)[['movie_title','director_name','duration']].head(5)
print("\n5 longest movies:")
print(longest_movies)


# Flights missing values
print("\nMissing values in flights dataset:")
print(flights.isnull().sum())

# Fill missing values in a numeric column (example: dep_delay)
if 'dep_delay' in flights.columns:
    flights['dep_delay'] = flights['dep_delay'].fillna(flights['dep_delay'].mean())
    print("\nMissing values in dep_delay filled with mean.")