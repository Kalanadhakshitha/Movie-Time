from app import app, db
from models import Movie

movies_data = [
    {"title": "The Dark Knight", "poster_url": "https://image.tmdb.org/t/p/w500/qJ2tW6WMUDux911r6m7haRef0WH.jpg", "category": "movie", "year": 2008, "rating": 9.0, "description": "Batman faces the Joker."},
    {"title": "Pulp Fiction", "poster_url": "https://image.tmdb.org/t/p/w500/d5iIlFn5s0ImszYzBPb8JPIfbXD.jpg", "category": "movie", "year": 1994, "rating": 8.9, "description": "Mob hitmen stories intertwine."},
    {"title": "Inception", "poster_url": "https://image.tmdb.org/t/p/w500/9gk7adHYeDvHkCSEqAvQNLV5Uge.jpg", "category": "movie", "year": 2010, "rating": 8.8, "description": "Dream heist thriller."},
    {"title": "The Matrix", "poster_url": "https://image.tmdb.org/t/p/w500/f89U3ADr1oiB1s9GkdPOEpXUk5H.jpg", "category": "movie", "year": 1999, "rating": 8.7, "description": "Reality is not what it seems."},
    {"title": "Avengers: Endgame", "poster_url": "https://image.tmdb.org/t/p/w500/or06FN3Dka5tukK1e9sl16pB3iy.jpg", "category": "movie", "year": 2019, "rating": 8.4, "description": "Final battle against Thanos."},
    {"title": "Barbie", "poster_url": "https://image.tmdb.org/t/p/w500/iuFNMS8U5cb6xfzi51Dbkovj7vM.jpg", "category": "movie", "year": 2023, "rating": 7.2, "description": "Life in Barbie Land."},
    {"title": "Breaking Bad", "poster_url": "https://image.tmdb.org/t/p/w500/ggFHVNu6YYI5L9pCfOacjizRGt.jpg", "category": "tv_show", "year": 2008, "rating": 9.5, "description": "Teacher becomes drug lord."},
    {"title": "Stranger Things", "poster_url": "https://image.tmdb.org/t/p/w500/49WJfeN0moxb9IPfGn8AIqMGskD.jpg", "category": "tv_show", "year": 2016, "rating": 8.7, "description": "Supernatural mysteries in small town."},
    {"title": "Game of Thrones", "poster_url": "https://image.tmdb.org/t/p/w500/1XS1oqL89opfnbLl8WnZY1O1uJx.jpg", "category": "tv_show", "year": 2011, "rating": 9.2, "description": "Battle for the Iron Throne."},
    {"title": "The Last of Us", "poster_url": "https://image.tmdb.org/t/p/w500/uKvVjHNqB5VmOrdxqAt2F7J78ED.jpg", "category": "tv_show", "year": 2023, "rating": 8.8, "description": "Post-apocalyptic survival."},
]

if __name__ == '__main__':
    with app.app_context():
        db.session.query(Movie).delete()
        for movie_data in movies_data:
            movie = Movie(**movie_data)
            db.session.add(movie)
        db.session.commit()
        print(f"✅ Seeded {len(movies_data)} items!")