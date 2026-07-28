import pandas as pd
import requests
from urllib.parse import quote
import time

TMDB_API_KEY = "5249828aa4d743f9e24e618b560ccaf9"

def fetch_poster_from_tmdb(title):
    try:
        url = f"https://api.themoviedb.org/3/search/movie?api_key={TMDB_API_KEY}&query={quote(title)}"
        response = requests.get(url, timeout=10)
        data = response.json()

        results = data.get("results", [])
        if results:
            poster_path = results[0].get("poster_path")
            if poster_path:
                return f"https://image.tmdb.org/t/p/w500{poster_path}"
    except Exception as e:
        print(f"Error for {title}: {e}")

    return "https://via.placeholder.com/300x400?text=No+Poster"

def update_posters():
    df = pd.read_csv("data/movies.csv")

    if "poster_url" not in df.columns:
        df["poster_url"] = ""

    for i, row in df.iterrows():
        title = str(row.get("title", "")).strip()
        if title:
            print(f"Fetching poster for: {title}")
            df.at[i, "poster_url"] = fetch_poster_from_tmdb(title)
            time.sleep(0.25)  # small delay to avoid hitting API too fast

    df.to_csv("data/movies.csv", index=False)
    print("Posters updated successfully!")

if __name__ == "__main__":
    update_posters()

# import requests
# import pandas as pd

# API_KEY = "5249828aa4d743f9e24e618b560ccaf9"

# def get_poster(title):
#     url = f"https://api.themoviedb.org/3/search/movie?api_key={API_KEY}&query={title}"
#     try:
#         res = requests.get(url).json()
#         if res["results"]:
#             poster_path = res["results"][0]["poster_path"]
#             if poster_path:
#                 return f"https://image.tmdb.org/t/p/w500{poster_path}"
#     except:
#         pass
#     return "https://via.placeholder.com/300x400?text=No+Poster"

# df = pd.read_csv("data/movies.csv")

# df["poster_url"] = df["title"].apply(get_poster)

# df.to_csv("data/movies.csv", index=False)

# print("✅ Posters updated!")