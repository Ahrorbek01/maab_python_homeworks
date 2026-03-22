import requests
import sqlite3
import json
import csv
from bs4 import BeautifulSoup


# =========================================================
# ======================= TASK 1 ==========================
# =========================================================

def task1_weather_parsing():
    print("\n========== TASK 1: WEATHER ==========")

    with open("weather.html", "r", encoding="utf-8") as file:
        soup = BeautifulSoup(file, "html.parser")

    rows = soup.find("tbody").find_all("tr")

    weather_data = []

    for row in rows:
        cols = row.find_all("td")
        day = cols[0].text.strip()
        temp_text = cols[1].text.strip().replace("°C", "")
        temp = int(temp_text)
        condition = cols[2].text.strip()

        weather_data.append({
            "day": day,
            "temperature": temp,
            "condition": condition
        })

    # Display data
    print("\nWeather Forecast:")
    for item in weather_data:
        print(item["day"], "-", item["temperature"], "°C -", item["condition"])

    # Highest temperature
    max_temp = max(weather_data, key=lambda x: x["temperature"])
    print("\nHighest Temperature Day:", max_temp["day"])

    # Sunny days
    sunny_days = [w["day"] for w in weather_data if w["condition"] == "Sunny"]
    print("Sunny Days:", sunny_days)

    # Average temperature
    avg_temp = sum(w["temperature"] for w in weather_data) / len(weather_data)
    print("Average Temperature:", round(avg_temp, 2), "°C")


# =========================================================
# ======================= TASK 2 ==========================
# =========================================================

def init_jobs_db():
    conn = sqlite3.connect("jobs.db")
    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS jobs (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT,
        company TEXT,
        location TEXT,
        description TEXT,
        link TEXT,
        UNIQUE(title, company, location)
    )
    """)

    conn.commit()
    return conn, cur


def scrape_jobs():
    print("\n========== TASK 2: JOB SCRAPING ==========")

    url = "https://realpython.github.io/fake-jobs/"
    response = requests.get(url)
    soup = BeautifulSoup(response.text, "html.parser")

    conn, cur = init_jobs_db()

    jobs = soup.find_all("div", class_="card-content")

    for job in jobs:
        title = job.find("h2").text.strip()
        company = job.find("h3").text.strip()
        location = job.find("p", class_="location").text.strip()
        description = job.find("div", class_="content").text.strip()
        link = job.find("a")["href"]

        try:
            # Insert new job
            cur.execute("""
            INSERT INTO jobs (title, company, location, description, link)
            VALUES (?, ?, ?, ?, ?)
            """, (title, company, location, description, link))

            print("Inserted:", title)

        except sqlite3.IntegrityError:
            # Update if exists
            cur.execute("""
            UPDATE jobs
            SET description = ?, link = ?
            WHERE title = ? AND company = ? AND location = ?
            """, (description, link, title, company, location))

            print("Updated:", title)

    conn.commit()
    conn.close()


def filter_and_export(location=None, company=None):
    conn = sqlite3.connect("jobs.db")
    cur = conn.cursor()

    query = "SELECT title, company, location, description, link FROM jobs WHERE 1=1"
    params = []

    if location:
        query += " AND location = ?"
        params.append(location)

    if company:
        query += " AND company = ?"
        params.append(company)

    cur.execute(query, params)
    results = cur.fetchall()

    with open("filtered_jobs.csv", "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["Title", "Company", "Location", "Description", "Link"])
        writer.writerows(results)

    conn.close()
    print("Filtered data exported to filtered_jobs.csv")


# =========================================================
# ======================= TASK 3 ==========================
# =========================================================

def scrape_demoblaze_laptops():
    print("\n========== TASK 3: DEMOBLAZE ==========")

    base_url = "https://www.demoblaze.com/"

    response = requests.get(base_url)
    soup = BeautifulSoup(response.text, "html.parser")

    # Find Laptops category link
    laptops_link = soup.find("a", string="Laptops")["href"]
    laptops_url = base_url + laptops_link

    response = requests.get(laptops_url)
    soup = BeautifulSoup(response.text, "html.parser")

    laptops = []

    items = soup.find_all("div", class_="card")

    for item in items:
        name = item.find("h4").text.strip()
        price = item.find("h5").text.strip()
        description = item.find("p").text.strip()

        laptops.append({
            "name": name,
            "price": price,
            "description": description
        })

    # Save JSON
    with open("laptops.json", "w", encoding="utf-8") as file:
        json.dump(laptops, file, indent=4)

    print("Laptop data saved to laptops.json")


# =========================================================
# ========================= MAIN ==========================
# =========================================================

if __name__ == "__main__":
    task1_weather_parsing()
    scrape_jobs()
    # Example filtering:
    # filter_and_export(location="New York")
    scrape_demoblaze_laptops()