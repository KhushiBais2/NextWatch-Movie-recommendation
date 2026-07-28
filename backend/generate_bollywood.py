import pandas as pd
import random
import os

def generate_synthetic_bollywood():
    first_names = ["Rahul", "Raj", "Prem", "Arjun", "Karan", "Rohan", "Kabir", "Aryan", "Aman", "Ravi",
                   "Priya", "Anjali", "Simran", "Naina", "Meera", "Aisha", "Kavya", "Pooja", "Neha", "Riya"]
    
    actors = [
        "Shah Rukh Khan", "Amitabh Bachchan", "Salman Khan", "Aamir Khan", "Hrithik Roshan",
        "Akshay Kumar", "Ranbir Kapoor", "Ranveer Singh", "Varun Dhawan", "Ayushmann Khurrana",
        "Deepika Padukone", "Priyanka Chopra", "Alia Bhatt", "Kareena Kapoor", "Katrina Kaif",
        "Anushka Sharma", "Shraddha Kapoor", "Kriti Sanon", "Kajol", "Madhuri Dixit",
        "Ajay Devgn", "Saif Ali Khan", "Sushant Singh Rajput", "Farhan Akhtar", "Tiger Shroff"
    ]
    
    genres_options = ["Action", "Drama", "Romance", "Comedy", "Thriller", "Musical", "Family", "Crime"]
    
    titles_prefix = ["Dilwale", "Kabhi", "Ek", "Main", "Hum", "Kuch", "Mera", "Pyaar", "Yeh", "Zindagi", "Dhoom", "Don"]
    titles_suffix = ["Dulhania", "Khushi", "Tha", "Hoon Na", "Gham", "Hota Hai", "Aur Tum", "Ka Punchnama", "Jawaani", "Na Milegi", "Gaya"]
    
    movies = []
    # 
    for i in range(1, 1001):
        # Generate Title
        title_type = random.choice([1, 2, 3])
        if title_type == 1:
            title = f"{random.choice(titles_prefix)} {random.choice(titles_suffix)}"
        elif title_type == 2:
            title = f"{random.choice(first_names)} Aur {random.choice(first_names)}"
        else:
            title = f"{random.choice(titles_prefix)} {random.choice(first_names)}"
            
        # Ensure uniqueness by appending year
        title = f"{title} ({random.randint(1990, 2024)})"
        
        # Cast
        movie_cast = random.sample(actors, k=random.randint(2, 4))
        
        # Genres
        movie_genres = random.sample(genres_options, k=random.randint(1, 3))
        
        # Rating
        rating = round(random.uniform(5.5, 9.5), 1)
        
        # Overview
        overview = f"A classic Bollywood {movie_genres[0].lower()} featuring {movie_cast[0]} and {movie_cast[1]}. When {random.choice(first_names)} meets {random.choice(first_names)}, their world turns upside down."
        
        # Poster URL
        encoded_title = title.split(' (')[0].replace(' ', '+')
        poster_url = f"https://via.placeholder.com/300x400/151520/ec4899?text={encoded_title}"
        
        movies.append({
            "id": i,
            "title": title,
            "genres": " ".join(movie_genres),
            "cast": ", ".join(movie_cast),
            "rating": rating,
            "overview": overview,
            "poster_url": poster_url
        })
        
    df = pd.DataFrame(movies)
    # Save into the data directory (relative to where script is run)
    os.makedirs('data', exist_ok=True)
    df.to_csv('data/movies.csv', index=False)
    print(f"Generated {len(df)} synthetic Bollywood movies at data/movies.csv")

if __name__ == '__main__':
    generate_synthetic_bollywood()
