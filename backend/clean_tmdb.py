import pandas as pd
import random
import os
import ast

def clean_tmdb():
    input_path = 'data/tmdb_5000_movies.csv'
    output_path = 'data/movies.csv' # We overwrite movies.csv so system works identically
    
    if not os.path.exists(input_path):
        print(f"Error: {input_path} not found. Please ensure it is in the data/ folder.")
        return
        
    df = pd.read_csv(input_path)
    print(f"Loaded {len(df)} movies from {input_path}...")
    
    # Parse the stringified JSON `[{"id": 28, "name": "Action"}]` into "Action, Adventure"
    def extract_names(col_val):
        try:
            items = ast.literal_eval(col_val)
            return " ".join([i['name'] for i in items]) if isinstance(items, list) else ""
        except:
            return ""

    if 'genres' in df.columns:
        df['genres_cleaned'] = df['genres'].apply(extract_names)
    else:
        df['genres_cleaned'] = ""
        
    # High-Definition Poster Pool so the UI looks incredible
    posters = [
        "https://images.unsplash.com/photo-1536440136628-849c177e76a1?crop=entropy&cs=tinysrgb&fit=crop&fm=jpg&h=600&w=400",
        "https://images.unsplash.com/photo-1542204165-65bf26472b9b?crop=entropy&cs=tinysrgb&fit=crop&fm=jpg&h=600&w=400",
        "https://images.unsplash.com/photo-1626814026160-2237a95fc5a0?crop=entropy&cs=tinysrgb&fit=crop&fm=jpg&h=600&w=400",
        "https://images.unsplash.com/photo-1517604931442-7e0c8ed2963c?crop=entropy&cs=tinysrgb&fit=crop&fm=jpg&h=600&w=400",
        "https://images.unsplash.com/photo-1440404653325-ab127d49abc1?crop=entropy&cs=tinysrgb&fit=crop&fm=jpg&h=600&w=400",
        "https://images.unsplash.com/photo-1608889175123-8ee362201f81?crop=entropy&cs=tinysrgb&fit=crop&fm=jpg&h=600&w=400",
        "https://images.unsplash.com/photo-1485846234645-a62644f84728?crop=entropy&cs=tinysrgb&fit=crop&fm=jpg&h=600&w=400"
    ]
    
    # Streaming Platforms for UI badging
    platforms = ["Netflix", "Amazon Prime", "Disney+", "Hulu", "HBO Max"]
    
    clean_movies = []
    
    for idx, row in df.iterrows():
        # Parse Release Year safely
        release_year = ""
        try:
            val = row.get('release_date')
            if pd.notna(val):
                release_year = str(val).split('-')[0]
        except:
            pass
            
        clean_movies.append({
            "id": row.get('id', idx),
            "title": row.get('title', row.get('original_title', 'Unknown')),
            "release_year": release_year,
            "genres": row.get('genres_cleaned', ""),
            "overview": row.get('overview', "No overview available."),
            "rating": round(float(row.get('vote_average', 0.0)), 1),
            # Format budget $237M
            "budget": f"${row.get('budget', 0):,} " if pd.notna(row.get('budget')) and row.get('budget', 0) > 0 else "Unknown Budget",
            "runtime": f"{int(row.get('runtime', 0))} min" if pd.notna(row.get('runtime')) else "Unknown",
            "tagline": row.get('tagline', ""),
            "poster_url": random.choice(posters),
            "platform": random.choice(platforms)
        })
        
    clean_df = pd.DataFrame(clean_movies)
    clean_df = clean_df.fillna("")
    clean_df.to_csv(output_path, index=False)
    print(f"Successfully processed {len(clean_df)} TMDB movies. Overwrote {output_path}!")

if __name__ == '__main__':
    clean_tmdb()
