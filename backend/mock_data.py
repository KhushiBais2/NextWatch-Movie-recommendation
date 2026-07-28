import pandas as pd
import os

def generate_mock_data():
    data = [
        {"id": 1, "title": "The Matrix", "genres": "Action Sci-Fi", "overview": "A computer hacker learns from mysterious rebels about the true nature of his reality and his role in the war against its controllers.", "poster_url": "https://images.unsplash.com/photo-1526374965328-7f61d4dc18c5?crop=entropy&cs=tinysrgb&fit=crop&fm=jpg&h=400&w=300"},
        {"id": 2, "title": "Inception", "genres": "Action Sci-Fi Thriller", "overview": "A thief who steals corporate secrets through the use of dream-sharing technology is given the inverse task of planting an idea into the mind of a C.E.O.", "poster_url": "https://images.unsplash.com/photo-1541701494587-cb58502866ab?crop=entropy&cs=tinysrgb&fit=crop&fm=jpg&h=400&w=300"},
        {"id": 3, "title": "Interstellar", "genres": "Adventure Drama Sci-Fi", "overview": "A team of explorers travel through a wormhole in space in an attempt to ensure humanity's survival.", "poster_url": "https://images.unsplash.com/photo-1444703686981-a3abbc4d4fe3?crop=entropy&cs=tinysrgb&fit=crop&fm=jpg&h=400&w=300"},
        {"id": 4, "title": "The Dark Knight", "genres": "Action Crime Drama", "overview": "When the menace known as the Joker wreaks havoc and chaos on the people of Gotham, Batman must accept one of the greatest psychological and physical tests of his ability to fight injustice.", "poster_url": "https://images.unsplash.com/photo-1509281373149-e957c6296406?crop=entropy&cs=tinysrgb&fit=crop&fm=jpg&h=400&w=300"},
        {"id": 5, "title": "Pulp Fiction", "genres": "Crime Drama", "overview": "The lives of two mob hitmen, a boxer, a gangster and his wife, and a pair of diner bandits intertwine in four tales of violence and redemption.", "poster_url": "https://images.unsplash.com/photo-1585647347384-2593bc35786b?crop=entropy&cs=tinysrgb&fit=crop&fm=jpg&h=400&w=300"},
        {"id": 6, "title": "Fight Club", "genres": "Drama", "overview": "An insomniac office worker and a devil-may-care soap maker form an underground fight club that evolves into much more.", "poster_url": "https://images.unsplash.com/photo-1555529733-0e670560f7e1?crop=entropy&cs=tinysrgb&fit=crop&fm=jpg&h=400&w=300"},
        {"id": 7, "title": "Forrest Gump", "genres": "Drama Romance", "overview": "The presidencies of Kennedy and Johnson, the Vietnam War, the Watergate scandal and other historical events unfold from the perspective of an Alabama man with an IQ of 75, whose only desire is to be reunited with his childhood sweetheart.", "poster_url": "https://images.unsplash.com/photo-1498307833015-e7b400441eb8?crop=entropy&cs=tinysrgb&fit=crop&fm=jpg&h=400&w=300"},
        {"id": 8, "title": "The Godfather", "genres": "Crime Drama", "overview": "The aging patriarch of an organized crime dynasty transfers control of his clandestine empire to his reluctant son.", "poster_url": "https://images.unsplash.com/photo-1582230200317-2722fdcb3284?crop=entropy&cs=tinysrgb&fit=crop&fm=jpg&h=400&w=300"},
        {"id": 9, "title": "The Lord of the Rings: The Fellowship of the Ring", "genres": "Action Adventure Drama", "overview": "A meek Hobbit from the Shire and eight companions set out on a journey to destroy the powerful One Ring and save Middle-earth from the Dark Lord Sauron.", "poster_url": "https://images.unsplash.com/photo-1534447677768-be436bb09401?crop=entropy&cs=tinysrgb&fit=crop&fm=jpg&h=400&w=300"},
        {"id": 10, "title": "Titanic", "genres": "Drama Romance", "overview": "A seventeen-year-old aristocrat falls in love with a kind but poor artist aboard the luxurious, ill-fated R.M.S. Titanic.", "poster_url": "https://images.unsplash.com/photo-1494587416117-f102a2ac0a8d?crop=entropy&cs=tinysrgb&fit=crop&fm=jpg&h=400&w=300"},
        {"id": 11, "title": "The Shawshank Redemption", "genres": "Drama", "overview": "Two imprisoned men bond over a number of years, finding solace and eventual redemption through acts of common decency.", "poster_url": "https://images.unsplash.com/photo-1533134486753-c833f0edde8c?crop=entropy&cs=tinysrgb&fit=crop&fm=jpg&h=400&w=300"},
        {"id": 12, "title": "Avengers: Endgame", "genres": "Action Adventure Sci-Fi", "overview": "After the devastating events of Infinity War, the universe is in ruins. With the help of remaining allies, the Avengers assemble once more in order to reverse Thanos' actions and restore balance to the universe.", "poster_url": "https://images.unsplash.com/photo-1608889175123-8ee362201f81?crop=entropy&cs=tinysrgb&fit=crop&fm=jpg&h=400&w=300"},
        {"id": 13, "title": "Jurassic Park", "genres": "Action Adventure Sci-Fi", "overview": "A pragmatic paleontologist visiting an almost complete theme park is tasked with protecting a couple of kids after a power failure causes the park's cloned dinosaurs to run loose.", "poster_url": "https://images.unsplash.com/photo-1518467140884-25e227df7a39?crop=entropy&cs=tinysrgb&fit=crop&fm=jpg&h=400&w=300"},
        {"id": 14, "title": "Star Wars: Episode IV - A New Hope", "genres": "Action Adventure Fantasy Sci-Fi", "overview": "Luke Skywalker joins forces with a Jedi Knight, a cocky pilot, a Wookiee and two droids to save the galaxy from the Empire's world-destroying battle station.", "poster_url": "https://images.unsplash.com/photo-1478479405421-ce83c92fb3ba?crop=entropy&cs=tinysrgb&fit=crop&fm=jpg&h=400&w=300"},
        {"id": 15, "title": "Spider-Man: Into the Spider-Verse", "genres": "Animation Action Adventure", "overview": "Teen Miles Morales becomes the Spider-Man of his universe, and must join with five spider-powered individuals from other dimensions to stop a threat for all realities.", "poster_url": "https://images.unsplash.com/photo-1534809027769-b00d750a6bac?crop=entropy&cs=tinysrgb&fit=crop&fm=jpg&h=400&w=300"},
    ]
    df = pd.DataFrame(data)
    
    # Ensure data directory exists
    os.makedirs('data', exist_ok=True)
    
    df.to_csv('data/movies.csv', index=False)
    print(f"Mock dataset generated at data/movies.csv with {len(df)} records.")

if __name__ == '__main__':
    generate_mock_data()
