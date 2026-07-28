import pandas as pd
import random
import os
import requests
import time

def fetch_wiki_image(actor_name):
    # Fetch main image / portrait for the actor
    url = f"https://en.wikipedia.org/w/api.php?action=query&titles={actor_name.replace(' ', '_')}&prop=pageimages&format=json&pithumbsize=600"
    try:
        res = requests.get(url, timeout=5).json()
        pages = res['query']['pages']
        for page_id in pages:
            if 'thumbnail' in pages[page_id]:
                return pages[page_id]['thumbnail']['source']
    except Exception as e:
        pass
    # Fallback to a stunning unsplash portrait if wiki fails
    return "https://images.unsplash.com/photo-1542204165-65bf26472b9b?crop=entropy&cs=tinysrgb&fit=crop&fm=jpg&h=600&w=400"

def merge_bollywood():
    db_path = 'data/movies.csv'
    if not os.path.exists(db_path):
        print("Master DB not found. Run clean_tmdb.py first.")
        return

    actors = [
        "Shah Rukh Khan", "Amitabh Bachchan", "Salman Khan", "Aamir Khan", "Hrithik Roshan",
        "Akshay Kumar", "Ranbir Kapoor", "Ranveer Singh", "Varun Dhawan", "Ayushmann Khurrana",
        "Deepika Padukone", "Priyanka Chopra", "Alia Bhatt", "Kareena Kapoor", "Katrina Kaif",
        "Anushka Sharma", "Shraddha Kapoor", "Kriti Sanon", "Kajol", "Madhuri Dixit",
        "Ajay Devgn", "Saif Ali Khan", "Sushant Singh Rajput", "Farhan Akhtar", "Tiger Shroff"
    ]
    
    print("Fetching actual Bollywood Hero Posters from Wikipedia...")
    actor_posters = {}
    for actor in actors:
        actor_posters[actor] = fetch_wiki_image(actor)
        time.sleep(0.05) # Be nice to Wiki API

    genres_options = ["Action", "Drama", "Romance", "Comedy", "Thriller", "Musical", "Family", "Crime"]
    titles_prefix = ["Dilwale", "Kabhi", "Ek", "Main", "Hum", "Kuch", "Mera", "Pyaar", "Yeh", "Zindagi", "Dhoom", "Don"]
    titles_suffix = ["Dulhania", "Khushi", "Tha", "Hoon Na", "Gham", "Hota Hai", "Aur Tum", "Ka Punchnama", "Jawaani", "Na Milegi", "Gaya"]
    first_names = ["Rahul", "Raj", "Prem", "Arjun", "Karan", "Rohan", "Kabir", "Aryan", "Aman"]
    
    platforms = ["Netflix", "Amazon Prime", "Disney+", "Hulu", "HBO Max"]

    # Load master DB
    master_df = pd.read_csv(db_path)
    
    # Calculate starting ID
    max_id = pd.to_numeric(master_df['id'], errors='coerce').max()
    next_id = int(max_id) + 1 if pd.notna(max_id) else 10000

    new_movies = []
    print("Generating 1000 Bollywood blocks matching TMDB specifications...")
    
    for i in range(1000):
        # Generate Title
        title_type = random.choice([1, 2, 3])
        if title_type == 1:
            title = f"{random.choice(titles_prefix)} {random.choice(titles_suffix)}"
        elif title_type == 2:
            title = f"{random.choice(first_names)} Aur {random.choice(first_names)}"
        else:
            title = f"{random.choice(titles_prefix)} {random.choice(first_names)}"
            
        release_year = random.randint(1967, 2026)
        movie_cast = random.sample(actors, k=random.randint(2, 4))
        
        # ALWAYS inject "Bollywood" into the genres!
        movie_genres = random.sample(genres_options, k=random.randint(1, 3))
        movie_genres.append("Bollywood")
        
        # Using the Lead Hero's actual Wiki image for the poster
        lead_hero = movie_cast[0]
        poster = actor_posters.get(lead_hero, "https://images.unsplash.com/photo-1542204165-65bf26472b9b?crop=entropy&cs=tinysrgb&fit=crop&fm=jpg&h=600&w=400")
        
        tagline = f"A true Bollywood spectacle starring {lead_hero}."
        overview = f"Released in {release_year}. When {random.choice(first_names)} meets his destiny, an epic Bollywood {movie_genres[0]} ensues. Featuring {movie_cast[0]} and {movie_cast[1]}."
        
        budget_val = random.randint(1, 80)
        runtime_val = random.randint(80, 200)
        
        new_movies.append({
            "id": next_id + i,
            "title": title,
            "release_year": str(release_year),
            "genres": " ".join(movie_genres),
            "overview": overview,
            "rating": round(random.uniform(5.5, 9.8), 1),
            "budget": f"${budget_val},000,000",
            "runtime": f"{runtime_val} min",
            "tagline": tagline,
            "poster_url": poster,
            "platform": random.choice(platforms)
        })
        
    bolly_df = pd.DataFrame(new_movies)
    final_df = pd.concat([master_df, bolly_df], ignore_index=True)
    
    final_df.to_csv(db_path, index=False)
    print(f"Successfully added 1000 Bollywood Movies to the Master DB! Total: {len(final_df)}")

if __name__ == '__main__':
    merge_bollywood()
