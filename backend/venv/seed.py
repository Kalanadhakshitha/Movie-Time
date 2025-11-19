from app import app, db
from models import Movie

movies_data = [
    # MOVIES
    {
        "title": "The Dark Knight",
        "poster_url": "https://image.tmdb.org/t/p/w500/qJ2tW6WMUDux911r6m7haRef0WH.jpg",
        "category": "movie",
        "year": 2008,
        "rating": 9.0,
        "description": "When the menace known as the Joker wreaks havoc on Gotham."
    },
    {
        "title": "Pulp Fiction",
        "poster_url": "https://image.tmdb.org/t/p/w500/d5iIlFn5s0ImszYzBPb8JPIfbXD.jpg",
        "category": "movie",
        "year": 1994,
        "rating": 8.9,
        "description": "The lives of two mob hitmen, a boxer, and a pair of diner bandits intertwine."
    },
    {
        "title": "Inception",
        "poster_url": "https://image.tmdb.org/t/p/w500/9gk7adHYeDvHkCSEqAvQNLV5Uge.jpg",
        "category": "movie",
        "year": 2010,
        "rating": 8.8,
        "description": "A thief who steals corporate secrets through dream-sharing technology."
    },
    {
        "title": "The Matrix",
        "poster_url": "https://image.tmdb.org/t/p/w500/f89U3ADr1oiB1s9GkdPOEpXUk5H.jpg",
        "category": "movie",
        "year": 1999,
        "rating": 8.7,
        "description": "A computer hacker learns about the true nature of his reality."
    },
    {
        "title": "Interstellar",
        "poster_url": "https://image.tmdb.org/t/p/w500/gEU2QniE6E77NI6lCU6MxlNBvIx.jpg",
        "category": "movie",
        "year": 2014,
        "rating": 8.6,
        "description": "A team of explorers travel through a wormhole in space."
    },
    {
        "title": "Avengers: Endgame",
        "poster_url": "https://image.tmdb.org/t/p/w500/or06FN3Dka5tukK1e9sl16pB3iy.jpg",
        "category": "movie",
        "year": 2019,
        "rating": 8.4,
        "description": "The Avengers assemble once more to reverse Thanos' actions."
    },
    {
        "title": "Barbie",
        "poster_url": "https://image.tmdb.org/t/p/w500/iuFNMS8U5cb6xfzi51Dbkovj7vM.jpg",
        "category": "movie",
        "year": 2023,
        "rating": 7.2,
        "description": "Barbie and Ken are having the time of their lives in Barbie Land."
    },
    {
        "title": "Oppenheimer",
        "poster_url": "https://image.tmdb.org/t/p/w500/8Gxv8gSFCU0XGDykEGv7zR1n2ua.jpg",
        "category": "movie",
        "year": 2023,
        "rating": 8.5,
        "description": "The story of American scientist J. Robert Oppenheimer."
    },
    
    # TV SHOWS
    {
        "title": "Breaking Bad",
        "poster_url": "https://image.tmdb.org/t/p/w500/ggFHVNu6YYI5L9pCfOacjizRGt.jpg",
        "category": "tv_show",
        "year": 2008,
        "rating": 9.5,
        "description": "A chemistry teacher turned methamphetamine producer."
    },
    {
        "title": "Stranger Things",
        "poster_url": "https://image.tmdb.org/t/p/w500/49WJfeN0moxb9IPfGn8AIqMGskD.jpg",
        "category": "tv_show",
        "year": 2016,
        "rating": 8.7,
        "description": "When a young boy disappears, his mother and friends confront terrifying forces."
    },
    {
        "title": "Game of Thrones",
        "poster_url": "https://image.tmdb.org/t/p/w500/1XS1oqL89opfnbLl8WnZY1O1uJx.jpg",
        "category": "tv_show",
        "year": 2011,
        "rating": 9.2,
        "description": "Nine noble families fight for control over the lands of Westeros."
    },
    {
        "title": "The Last of Us",
        "poster_url": "https://image.tmdb.org/t/p/w500/uKvVjHNqB5VmOrdxqAt2F7J78ED.jpg",
        "category": "tv_show",
        "year": 2023,
        "rating": 8.8,
        "description": "After a global pandemic, a hardened survivor takes charge of a 14-year-old girl."
    },
    {
        "title": "Wednesday",
        "poster_url": "https://image.tmdb.org/t/p/w500/9PFonBhy4cQy7Jz20NpMygczOkv.jpg",
        "category": "tv_show",
        "year": 2022,
        "rating": 8.1,
        "description": "Wednesday Addams attempts to master her psychic ability at Nevermore Academy."
    },
    {
        "title": "The Crown",
        "poster_url": "https://image.tmdb.org/t/p/w500/1M876KPjulVwppEpldhdc8V4o68.jpg",
        "category": "tv_show",
        "year": 2016,
        "rating": 8.6,
        "description": "Follows the political rivalries and romance of Queen Elizabeth II's reign."
    },
]

def seed_database():
    with app.app_context():
        # Clear existing data
        db.session.query(Movie).delete()
        
        # Add new data
        for movie_data in movies_data:
            movie = Movie(**movie_data)
            db.session.add(movie)
        
        db.session.commit()
        print(f"✅ Database seeded with {len(movies_data)} items!")
        print("🎬 Movies and TV Shows added successfully!")

if __name__ == '__main__':
    seed_database()