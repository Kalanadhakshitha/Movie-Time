from flask import Flask, jsonify, request
from flask_cors import CORS
from flask_jwt_extended import JWTManager, create_access_token, jwt_required, get_jwt_identity
from models import db, User, Movie, Rating
from extensions import bcrypt
import os
from datetime import timedelta

basedir = os.path.abspath(os.path.dirname(__file__))

app = Flask(__name__)

# CORS - Allow all origins with credentials
CORS(app, supports_credentials=True, resources={
    r"/api/*": {
        "origins": "*",
        "methods": ["GET", "POST", "PUT", "DELETE", "OPTIONS"],
        "allow_headers": ["Content-Type", "Authorization"],
        "expose_headers": ["Content-Type", "Authorization"]
    }
})

# Database Configuration
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + os.path.join(basedir, 'data.db')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# JWT Configuration
app.config['JWT_SECRET_KEY'] = 'movie-time-super-secret-key-2024'
app.config['JWT_ACCESS_TOKEN_EXPIRES'] = timedelta(days=1)
app.config['JWT_TOKEN_LOCATION'] = ['headers']
app.config['JWT_HEADER_NAME'] = 'Authorization'
app.config['JWT_HEADER_TYPE'] = 'Bearer'

# Initialize extensions
db.init_app(app)
bcrypt.init_app(app)
jwt = JWTManager(app)

# JWT Error Handlers
@jwt.expired_token_loader
def expired_token_callback(jwt_header, jwt_payload):
    return jsonify({'msg': 'Token has expired'}), 401

@jwt.invalid_token_loader
def invalid_token_callback(error):
    return jsonify({'msg': 'Invalid token', 'error': str(error)}), 401

@jwt.unauthorized_loader
def missing_token_callback(error):
    return jsonify({'msg': 'Missing token', 'error': str(error)}), 401

# Health Check
@app.route('/api/health', methods=['GET'])
def health_check():
    return jsonify({"status": "ok", "message": "Movie Time API is running"}), 200

# AUTH ROUTES
@app.route('/api/register', methods=['POST'])
def register():
    try:
        data = request.get_json()
        username = data.get('username')
        email = data.get('email')
        password = data.get('password')
        
        if not username or not email or not password:
            return jsonify({"msg": "All fields required"}), 400
        
        if User.query.filter_by(username=username).first():
            return jsonify({"msg": "Username already exists"}), 400
            
        if User.query.filter_by(email=email).first():
            return jsonify({"msg": "Email already exists"}), 400
        
        new_user = User(username=username, email=email)
        new_user.set_password(password)
        db.session.add(new_user)
        db.session.commit()
        
        print(f"✅ User registered: {username}")
        return jsonify({"message": "Registration successful"}), 201
    except Exception as e:
        db.session.rollback()
        print(f"❌ Registration error: {str(e)}")
        return jsonify({"msg": str(e)}), 500

@app.route('/api/login', methods=['POST'])
def login():
    try:
        data = request.get_json()
        username = data.get('username')
        password = data.get('password')
        
        if not username or not password:
            return jsonify({"msg": "Username and password required"}), 400
        
        user = User.query.filter_by(username=username).first()
        
        if user and user.check_password(password):
            access_token = create_access_token(identity=str(user.id))
            print(f"✅ Login successful: {username} (ID: {user.id})")
            print(f"✅ Token generated: {access_token[:50]}...")
            return jsonify({
                "access_token": access_token,
                "username": user.username,
                "user_id": user.id
            }), 200
        
        print(f"❌ Login failed: Invalid credentials for {username}")
        return jsonify({"msg": "Invalid username or password"}), 401
    except Exception as e:
        print(f"❌ Login error: {str(e)}")
        return jsonify({"msg": str(e)}), 500

# CONTENT ROUTES
@app.route('/api/all-content', methods=['GET'])
@jwt_required()
def get_all_content():
    try:
        user_id = get_jwt_identity()
        print(f"✅ Authenticated user ID: {user_id}")
        all_items = Movie.query.all()
        print(f"✅ Returning {len(all_items)} items")
        return jsonify([item.to_dict() for item in all_items]), 200
    except Exception as e:
        print(f"❌ Error fetching all content: {str(e)}")
        return jsonify({"msg": str(e)}), 500

@app.route('/api/movies', methods=['GET'])
@jwt_required()
def get_movies():
    try:
        user_id = get_jwt_identity()
        print(f"✅ Authenticated user ID: {user_id}")
        movies = Movie.query.filter_by(category='movie').all()
        print(f"✅ Returning {len(movies)} movies")
        return jsonify([movie.to_dict() for movie in movies]), 200
    except Exception as e:
        print(f"❌ Error fetching movies: {str(e)}")
        return jsonify({"msg": str(e)}), 500

@app.route('/api/tv-shows', methods=['GET'])
@jwt_required()
def get_tv_shows():
    try:
        user_id = get_jwt_identity()
        print(f"✅ Authenticated user ID: {user_id}")
        shows = Movie.query.filter_by(category='tv_show').all()
        print(f"✅ Returning {len(shows)} TV shows")
        return jsonify([show.to_dict() for show in shows]), 200
    except Exception as e:
        print(f"❌ Error fetching TV shows: {str(e)}")
        return jsonify({"msg": str(e)}), 500

# SEARCH ROUTE
@app.route('/api/search', methods=['GET'])
@jwt_required()
def search_content():
    try:
        query = request.args.get('q', '').lower()
        
        if not query:
            return jsonify({"msg": "Search query required"}), 400
        
        results = Movie.query.filter(
            db.or_(
                Movie.title.ilike(f'%{query}%'),
                Movie.category.ilike(f'%{query}%'),
                Movie.description.ilike(f'%{query}%')
            )
        ).all()
        
        print(f"✅ Search for '{query}': {len(results)} results found")
        return jsonify([movie.to_dict() for movie in results]), 200
    except Exception as e:
        print(f"❌ Search error: {str(e)}")
        return jsonify({"msg": str(e)}), 500

# WATCHLIST ROUTES
@app.route('/api/watchlist', methods=['GET'])
@jwt_required()
def get_watchlist():
    try:
        user_id = get_jwt_identity()
        user = User.query.get(int(user_id))
        if not user:
            return jsonify({"msg": "User not found"}), 404
        print(f"✅ Returning watchlist for user {user_id}: {len(user.watchlist)} items")
        return jsonify([movie.to_dict() for movie in user.watchlist]), 200
    except Exception as e:
        print(f"❌ Error fetching watchlist: {str(e)}")
        return jsonify({"msg": str(e)}), 500

@app.route('/api/watchlist/add', methods=['POST'])
@jwt_required()
def add_to_watchlist():
    try:
        user_id = get_jwt_identity()
        user = User.query.get(int(user_id))
        data = request.get_json()
        movie_id = data.get('movie_id')
        movie = Movie.query.get(movie_id)
        
        if not movie:
            return jsonify({"msg": "Movie not found"}), 404
        if movie in user.watchlist:
            return jsonify({"msg": "Already in watchlist"}), 400
        
        user.watchlist.append(movie)
        db.session.commit()
        print(f"✅ Added movie {movie_id} to watchlist for user {user_id}")
        return jsonify({"message": "Added to watchlist"}), 201
    except Exception as e:
        db.session.rollback()
        print(f"❌ Error adding to watchlist: {str(e)}")
        return jsonify({"msg": str(e)}), 500

@app.route('/api/watchlist/remove', methods=['POST'])
@jwt_required()
def remove_from_watchlist():
    try:
        user_id = get_jwt_identity()
        user = User.query.get(int(user_id))
        data = request.get_json()
        movie_id = data.get('movie_id')
        movie = Movie.query.get(movie_id)
        
        if movie in user.watchlist:
            user.watchlist.remove(movie)
            db.session.commit()
            print(f"✅ Removed movie {movie_id} from watchlist for user {user_id}")
            return jsonify({"message": "Removed from watchlist"}), 200
        return jsonify({"msg": "Not in watchlist"}), 404
    except Exception as e:
        db.session.rollback()
        print(f"❌ Error removing from watchlist: {str(e)}")
        return jsonify({"msg": str(e)}), 500

# RATING ROUTES
@app.route('/api/rate', methods=['POST'])
@jwt_required()
def rate_movie():
    try:
        user_id = get_jwt_identity()
        data = request.get_json()
        movie_id = data.get('movie_id')
        rating_value = data.get('rating')
        
        if not movie_id or not rating_value:
            return jsonify({"msg": "Movie ID and rating required"}), 400
        
        if rating_value < 1 or rating_value > 5:
            return jsonify({"msg": "Rating must be between 1 and 5"}), 400
        
        existing_rating = Rating.query.filter_by(
            user_id=int(user_id), 
            movie_id=movie_id
        ).first()
        
        if existing_rating:
            existing_rating.rating = rating_value
            db.session.commit()
            print(f"✅ Updated rating for movie {movie_id} by user {user_id}: {rating_value} stars")
            return jsonify({"message": "Rating updated successfully"}), 200
        else:
            new_rating = Rating(
                user_id=int(user_id),
                movie_id=movie_id,
                rating=rating_value
            )
            db.session.add(new_rating)
            db.session.commit()
            print(f"✅ New rating for movie {movie_id} by user {user_id}: {rating_value} stars")
            return jsonify({"message": "Rating added successfully"}), 201
    except Exception as e:
        db.session.rollback()
        print(f"❌ Rating error: {str(e)}")
        return jsonify({"msg": str(e)}), 500

@app.route('/api/movie/<int:movie_id>/rating', methods=['GET'])
@jwt_required()
def get_movie_rating(movie_id):
    try:
        user_id = get_jwt_identity()
        
        user_rating = Rating.query.filter_by(
            user_id=int(user_id),
            movie_id=movie_id
        ).first()
        
        all_ratings = Rating.query.filter_by(movie_id=movie_id).all()
        avg_rating = sum([r.rating for r in all_ratings]) / len(all_ratings) if all_ratings else 0
        
        return jsonify({
            "user_rating": user_rating.rating if user_rating else 0,
            "average_rating": round(avg_rating, 1),
            "total_ratings": len(all_ratings)
        }), 200
    except Exception as e:
        print(f"❌ Get rating error: {str(e)}")
        return jsonify({"msg": str(e)}), 500

# PROFILE ROUTES
@app.route('/api/profile', methods=['GET'])
@jwt_required()
def get_profile():
    try:
        user_id = get_jwt_identity()
        user = User.query.get(int(user_id))
        if not user:
            return jsonify({"msg": "User not found"}), 404
        return jsonify({
            "username": user.username,
            "email": user.email,
            "watchlist_count": len(user.watchlist)
        }), 200
    except Exception as e:
        print(f"❌ Error fetching profile: {str(e)}")
        return jsonify({"msg": str(e)}), 500

@app.route('/api/profile/update', methods=['POST'])
@jwt_required()
def update_profile():
    try:
        user_id = get_jwt_identity()
        user = User.query.get(int(user_id))
        data = request.get_json()
        
        new_username = data.get('username')
        new_email = data.get('email')
        new_password = data.get('password')
        
        if new_username and new_username != user.username:
            if User.query.filter_by(username=new_username).first():
                return jsonify({"msg": "Username already taken"}), 400
            user.username = new_username
        
        if new_email and new_email != user.email:
            if User.query.filter_by(email=new_email).first():
                return jsonify({"msg": "Email already taken"}), 400
            user.email = new_email
        
        if new_password:
            user.set_password(new_password)
        
        db.session.commit()
        print(f"✅ Profile updated for user {user_id}")
        return jsonify({"message": "Profile updated successfully"}), 200
    except Exception as e:
        db.session.rollback()
        print(f"❌ Error updating profile: {str(e)}")
        return jsonify({"msg": str(e)}), 500

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
        print("=" * 50)
        print("✅ Database created successfully!")
        print("🎬 Movie Time Backend Starting...")
        print("=" * 50)
    app.run(debug=True, port=5000, host='0.0.0.0')