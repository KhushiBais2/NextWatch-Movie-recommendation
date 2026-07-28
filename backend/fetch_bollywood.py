# import urllib.request
# import json
# import pandas as pd
# import os
# import time

# def fetch_wikipedia_bollywood_movies(target_count=1000):
#     print(f"Fetching up to {target_count} Bollywood movies from Wikipedia API...")
#     url = "https://en.wikipedia.org/w/api.php?action=query&list=categorymembers&cmtitle=Category:Hindi-language_films&cmlimit=500&cmtype=page&format=json"
    
#     movies = []
#     cmcontinue = None
    
#     while len(movies) < target_count:
#         req_url = url
#         if cmcontinue:
#             req_url += f"&cmcontinue={cmcontinue}"
            
#         req = urllib.request.Request(req_url, headers={'User-Agent': 'Mozilla/5.0'})
#         with urllib.request.urlopen(req) as response:
#             data = json.loads(response.read().decode())
            
#             members = data['query']['categorymembers']
#             for member in members:
#                 title = member['title']
#                 # Filter out lists and non-movies
#                 if not any(x in title.lower() for x in ["list", "category", "template", "cinema"]):
#                     # Clean up Wikipedia suffixes
#                     clean_title = title.replace(" (film)", "").replace(" (19", " (").replace(" (20", " (")
#                     movies.append({
#                         "id": member['pageid'],
#                         "title": clean_title,
#                         "raw_title": title
#                     })
#                 if len(movies) >= target_count:
#                     break
                    
#             if 'continue' in data and 'cmcontinue' in data['continue']:
#                 cmcontinue = data['continue']['cmcontinue']
#             else:
#                 break
                
#     print(f"Fetched {len(movies)} movie titles. Now fetching plots in batches. This will take ~10 seconds...")
    
#     final_data = []
    
#     for i in range(0, len(movies), 20):
#         batch = movies[i:i+20]
#         page_ids = "|".join([str(m['id']) for m in batch])
        
#         extract_url = f"https://en.wikipedia.org/w/api.php?action=query&prop=extracts&exintro=1&explaintext=1&pageids={page_ids}&format=json"
        
#         try:
#             req = urllib.request.Request(extract_url, headers={'User-Agent': 'Mozilla/5.0'})
#             with urllib.request.urlopen(req) as response:
#                 extract_data = json.loads(response.read().decode())
#                 pages = extract_data['query']['pages']
                
#                 for m in batch:
#                     page_id = str(m['id'])
#                     overview = pages.get(page_id, {}).get('extract', '')
                    
#                     if not overview or len(overview) < 15:
#                         overview = f"{m['title']} is a Bollywood/Hindi-language film."
                        
#                     # Remove newline characters from overview
#                     overview = overview.replace('\n', ' ').strip()
                        
#                     # Placeholder poster via via.placeholder
#                     title_url_encoded = m['title'].replace(' ', '+').split('(')[0].strip()
#                     poster_url = f"https://via.placeholder.com/300x400/151520/ec4899?text={title_url_encoded}"
                    
#                     final_data.append({
#                         "id": m['id'],
#                         "title": m['title'],
#                         "genres": "Bollywood Hindi Indian Drama", # Generic
#                         "overview": overview,
#                         "poster_url": poster_url
#                     })
#         except Exception as e:
#             print(f"Error fetching batch: {e}")
            
#     df = pd.DataFrame(final_data)
#     os.makedirs('data', exist_ok=True)
#     df.to_csv('data/movies.csv', index=False)
#     print(f"Successfully saved {len(df)} Bollywood movies to data/movies.csv")

# if __name__ == '__main__':
#     fetch_wikipedia_bollywood_movies(1000)





import urllib.request
import json
import pandas as pd
import os
import requests
from urllib.parse import quote

TMDB_API_KEY = "YOUR_TMDB_API_KEY"

def fetch_tmdb_poster(title):
    try:
        search_url = f"https://api.themoviedb.org/3/search/movie?api_key={TMDB_API_KEY}&query={quote(title)}"
        response = requests.get(search_url, timeout=10)
        data = response.json()

        results = data.get("results", [])
        if results:
            poster_path = results[0].get("poster_path")
            if poster_path:
                return f"https://image.tmdb.org/t/p/w500{poster_path}"
    except Exception as e:
        print(f"Poster fetch failed for {title}: {e}")

    return "https://via.placeholder.com/300x400?text=No+Poster"

def fetch_wikipedia_bollywood_movies(target_count=1000):
    print(f"Fetching up to {target_count} Bollywood movies from Wikipedia API...")
    url = "https://en.wikipedia.org/w/api.php?action=query&list=categorymembers&cmtitle=Category:Hindi-language_films&cmlimit=500&cmtype=page&format=json"

    movies = []
    cmcontinue = None

    while len(movies) < target_count:
        req_url = url
        if cmcontinue:
            req_url += f"&cmcontinue={cmcontinue}"

        req = urllib.request.Request(req_url, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req) as response:
            data = json.loads(response.read().decode())

            members = data['query']['categorymembers']
            for member in members:
                title = member['title']
                if not any(x in title.lower() for x in ["list", "category", "template", "cinema"]):
                    clean_title = title.replace(" (film)", "").replace(" (19", " (").replace(" (20", " (")
                    movies.append({
                        "id": member['pageid'],
                        "title": clean_title,
                        "raw_title": title
                    })
                if len(movies) >= target_count:
                    break

            if 'continue' in data and 'cmcontinue' in data['continue']:
                cmcontinue = data['continue']['cmcontinue']
            else:
                break

    print(f"Fetched {len(movies)} movie titles. Now fetching plots and posters...")

    final_data = []

    for i in range(0, len(movies), 20):
        batch = movies[i:i+20]
        page_ids = "|".join([str(m['id']) for m in batch])

        extract_url = f"https://en.wikipedia.org/w/api.php?action=query&prop=extracts&exintro=1&explaintext=1&pageids={page_ids}&format=json"

        try:
            req = urllib.request.Request(extract_url, headers={'User-Agent': 'Mozilla/5.0'})
            with urllib.request.urlopen(req) as response:
                extract_data = json.loads(response.read().decode())
                pages = extract_data['query']['pages']

                for m in batch:
                    page_id = str(m['id'])
                    overview = pages.get(page_id, {}).get('extract', '')

                    if not overview or len(overview) < 15:
                        overview = f"{m['title']} is a Bollywood/Hindi-language film."

                    overview = overview.replace('\n', ' ').strip()

                    poster_url = fetch_tmdb_poster(m['title'])

                    final_data.append({
                        "id": m['id'],
                        "title": m['title'],
                        "release_year": "",
                        "genres": "Bollywood Hindi Indian Drama",
                        "overview": overview,
                        "rating": 0.0,
                        "budget": "Unknown Budget",
                        "runtime": "",
                        "tagline": "",
                        "poster_url": poster_url,
                        "platform": "Netflix"
                    })

        except Exception as e:
            print(f"Error fetching batch: {e}")

    df = pd.DataFrame(final_data)
    os.makedirs('data', exist_ok=True)
    df.to_csv('data/movies.csv', index=False)
    print(f"Successfully saved {len(df)} Bollywood movies to data/movies.csv")

if __name__ == '__main__':
    fetch_wikipedia_bollywood_movies(1000)