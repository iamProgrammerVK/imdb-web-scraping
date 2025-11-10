from bs4 import BeautifulSoup
import requests
import pandas as pd

url = "https://www.imdb.com/chart/top/"
headers = {"User-Agent": "Mozilla/5.0"}

response = requests.get(url, headers=headers)
soup = BeautifulSoup(response.text, "html.parser")

# IMDb Top 250 is now inside a 'ul' with class 'ipc-metadata-list'
movies = soup.select("ul.ipc-metadata-list li.ipc-metadata-list-summary-item")

movie_data = []

for movie in movies:
    title_tag = movie.select_one("h3.ipc-title__text")
    year_tag = movie.select_one("span.cli-title-metadata-item")
    rating_tag = movie.select_one("span.ipc-rating-star--rating")
    link_tag = movie.select_one("a.ipc-title-link-wrapper")

    if title_tag:
        title = title_tag.get_text(strip=True)
        year = year_tag.get_text(strip=True) if year_tag else "N/A"
        rating = rating_tag.get_text(strip=True) if rating_tag else "N/A"
        link = "https://www.imdb.com" + link_tag["href"] if link_tag else "N/A"

        movie_data.append({
            "Title": title,
            "Year": year,
            "Rating": rating,
            "Link": link
        })

print(f" Found {len(movie_data)} movies.")

for movie in movie_data[:10]:
    print(f"{movie['Title']} ({movie['Year']}) - Rating: {movie['Rating']}")

df = pd.DataFrame(movie_data)
df.to_csv("imdb_top_250_movies.csv", index=False)
print("IMDb data saved successfully to imdb_top_250_movies.csv!")
