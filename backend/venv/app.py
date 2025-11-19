from flask import Flask, jsonify, request
from flask_cors import CORS
from flask_jwt_extended import create_access_token, jwt_required, get_jwt_identity
from models import db, User, Movie
from extensions import bcrypt, jwt
import os

basedir = os.path.abspath(os.path.dirname(__file__))

app = Flask(__name__)

# CORS Configuration
CORS(app, resources={
    r"/api/*": {
        "origins": "*",
        "allow_headers": ["Content-Type", "Authorization"],
        "methods": ["GET", "POST", "PUT", "DELETE", "OPTIONS"]
    }
})

# App Configuration
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + os.path.join(basedir, 'data.db')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['JWT_SECRET_KEY'] = 'movie-time-secret-key-2024'
app.config['JWT_ACCESS_TOKEN_EXPIRES'] = 86400  # 24 hours

db.init_app(app)
bcrypt.init_app(app)
jwt.init_app(app)

# JWT Error Handlers
@jwt.expired_token_loader
def expired_token_callback(jwt_header, jwt_payload):
    return jsonify({'msg': 'Token expired', 'error': 'token_expired'}), 401

@jwt.invalid_token_loader
def invalid_token_callback(error):
    return jsonify({'msg': 'Invalid token', 'error': 'invalid_token'}), 401

@jwt.unauthorized_loader
def missing_token_callback(error):
    return jsonify({'msg': 'No token', 'error': 'authorization_required'}), 401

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
        
        return jsonify({"message": "Registration successful"}), 201
    except Exception as e:
        db.session.rollback()
        return jsonify({"msg": str(e)}), 500

@app.route('/api/login', methods=['POST'])
def login():
    try:
        data = request.get_json()
        username = data.get('username')
        password = data.get('password')
        
        user = User.query.filter_by(username=username).first()
        
        if user and user.check_password(password):
            access_token = create_access_token(identity=user.id)
            return jsonify({
                "access_token": access_token,
                "username": user.username,
                "user_id": user.id
            }), 200
        
        return jsonify({"msg": "Invalid username or password"}), 401
    except Exception as e:
        return jsonify({"msg": str(e)}), 500

# CONTENT ROUTES
@app.route('/api/all-content', methods=['GET'])
@jwt_required()
def get_all_content():
    try:
        all_items = Movie.query.all()
        return jsonify([item.to_dict() for item in all_items]), 200
    except Exception as e:
        return jsonify({"msg": str(e)}), 500

@app.route('/api/movies', methods=['GET'])
@jwt_required()
def get_movies():
    try:
        movies = Movie.query.filter_by(category='movie').all()
        return jsonify([movie.to_dict() for movie in movies]), 200
    except Exception as e:
        return jsonify({"msg": str(e)}), 500

@app.route('/api/tv-shows', methods=['GET'])
@jwt_required()
def get_tv_shows():
    try:
        shows = Movie.query.filter_by(category='tv_show').all()
        return jsonify([show.to_dict() for show in shows]), 200
    except Exception as e:
        return jsonify({"msg": str(e)}), 500

# WATCHLIST ROUTES
@app.route('/api/watchlist', methods=['GET'])
@jwt_required()
def get_watchlist():
    try:
        user_id = get_jwt_identity()
        user = User.query.get(user_id)
        if not user:
            return jsonify({"msg": "User not found"}), 404
        return jsonify([movie.to_dict() for movie in user.watchlist]), 200
    except Exception as e:
        return jsonify({"msg": str(e)}), 500

@app.route('/api/watchlist/add', methods=['POST'])
@jwt_required()
def add_to_watchlist():
    try:
        user_id = get_jwt_identity()
        user = User.query.get(user_id)
        data = request.get_json()
        movie_id = data.get('movie_id')
        movie = Movie.query.get(movie_id)
        
        if not movie:
            return jsonify({"msg": "Movie not found"}), 404
        if movie in user.watchlist:
            return jsonify({"msg": "Already in watchlist"}), 400
        
        user.watchlist.append(movie)
        db.session.commit()
        return jsonify({"message": "Added to watchlist"}), 201
    except Exception as e:
        db.session.rollback()
        return jsonify({"msg": str(e)}), 500

@app.route('/api/watchlist/remove', methods=['POST'])
@jwt_required()
def remove_from_watchlist():
    try:
        user_id = get_jwt_identity()
        user = User.query.get(user_id)
        data = request.get_json()
        movie_id = data.get('movie_id')
        movie = Movie.query.get(movie_id)
        
        if movie in user.watchlist:
            user.watchlist.remove(movie)
            db.session.commit()
            return jsonify({"message": "Removed from watchlist"}), 200
        return jsonify({"msg": "Not in watchlist"}), 404
    except Exception as e:
        db.session.rollback()
        return jsonify({"msg": str(e)}), 500

# PROFILE ROUTES
@app.route('/api/profile', methods=['GET'])
@jwt_required()
def get_profile():
    try:
        user_id = get_jwt_identity()
        user = User.query.get(user_id)
        if not user:
            return jsonify({"msg": "User not found"}), 404
        return jsonify({
            "username": user.username,
            "email": user.email,
            "watchlist_count": len(user.watchlist)
        }), 200
    except Exception as e:
        return jsonify({"msg": str(e)}), 500

@app.route('/api/profile/update', methods=['POST'])
@jwt_required()
def update_profile():
    try:
        user_id = get_jwt_identity()
        user = User.query.get(user_id)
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
        return jsonify({"message": "Profile updated successfully"}), 200
    except Exception as e:
        db.session.rollback()
        return jsonify({"msg": str(e)}), 500

@app.route('/api/health', methods=['GET'])
def health_check():
    return jsonify({"status": "ok", "message": "Movie Time API is running"}), 200

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
        print("✅ Database created successfully!")
        print("🎬 Movie Time Backend is starting...")
    app.run(debug=True, port=5000, host='0.0.0.0')