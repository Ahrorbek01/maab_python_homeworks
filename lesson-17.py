import pandas as pd
import sqlite3

# =========================
# MERGING AND JOINING
# =========================

# 1. Inner Join on Chinook Database
conn = sqlite3.connect("chinook.db")

customers = pd.read_sql("SELECT * FROM customers", conn)
invoices = pd.read_sql("SELECT * FROM invoices", conn)

# inner join
customer_invoices = pd.merge(customers, invoices, on="CustomerId", how="inner")

# total invoices for each customer
invoice_count = customer_invoices.groupby("CustomerId")["InvoiceId"].count()
print("Total invoices for each customer:")
print(invoice_count)


# 2. Outer Join on Movie Data
movies = pd.read_csv("movie.csv")

df1 = movies[["director_name", "color"]]
df2 = movies[["director_name", "num_critic_for_reviews"]]

# left join
left_join = pd.merge(df1, df2, on="director_name", how="left")

# full outer join
outer_join = pd.merge(df1, df2, on="director_name", how="outer")

print("Left join rows:", len(left_join))
print("Outer join rows:", len(outer_join))


# =========================
# GROUPING AND AGGREGATING
# =========================

# 1. Grouped Aggregations on Titanic
titanic = pd.read_csv("titanic.csv")

titanic_group = titanic.groupby("Pclass").agg({
    "Age": "mean",
    "Fare": "sum",
    "PassengerId": "count"
})

print("\nTitanic grouped data:")
print(titanic_group)


# 2. Multi-level Grouping on Movie Data
movie_group = movies.groupby(["color", "director_name"]).agg({
    "num_critic_for_reviews": "sum",
    "duration": "mean"
})

print("\nMovie grouped data:")
print(movie_group)


# 3. Nested Grouping on Flights
flights = pd.read_csv("flights.csv")

flight_group = flights.groupby(["Year", "Month"]).agg({
    "FlightNum": "count",
    "ArrDelay": "mean",
    "DepDelay": "max"
})

print("\nFlights grouped data:")
print(flight_group)


# =========================
# APPLYING FUNCTIONS
# =========================

# 1. Apply function on Titanic
def age_group(age):
    if age < 18:
        return "Child"
    else:
        return "Adult"

titanic["Age_Group"] = titanic["Age"].apply(age_group)


# 2. Normalize Employee Salaries
employee = pd.read_csv("employee.csv")

employee["Normalized_Salary"] = employee.groupby("Department")["Salary"].transform(
    lambda x: (x - x.min()) / (x.max() - x.min())
)

print("\nEmployee salaries normalized:")
print(employee.head())


# 3. Custom Function on Movies
def movie_length(duration):
    if duration < 60:
        return "Short"
    elif duration <= 120:
        return "Medium"
    else:
        return "Long"

movies["Movie_Type"] = movies["duration"].apply(movie_length)


# =========================
# USING PIPE
# =========================

# 1. Pipeline on Titanic
def filter_survived(df):
    return df[df["Survived"] == 1]

def fill_age(df):
    df["Age"] = df["Age"].fillna(df["Age"].mean())
    return df

def fare_per_age(df):
    df["Fare_Per_Age"] = df["Fare"] / df["Age"]
    return df

titanic_pipe = (
    titanic
    .pipe(filter_survived)
    .pipe(fill_age)
    .pipe(fare_per_age)
)

print("\nTitanic pipeline result:")
print(titanic_pipe.head())


# 2. Pipeline on Flights
def filter_delay(df):
    return df[df["DepDelay"] > 30]

def delay_per_hour(df):
    df["Delay_Per_Hour"] = df["DepDelay"] / df["AirTime"]
    return df

flights_pipe = (
    flights
    .pipe(filter_delay)
    .pipe(delay_per_hour)
)

print("\nFlights pipeline result:")
print(flights_pipe.head())