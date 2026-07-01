import os
import random
from flask import Flask, session, render_template, request, jsonify, redirect, url_for
from common.database import Database
from models.users.views import user_blueprint
from models.products.views import product_blueprint
from models.ratings.views import rating_blueprint
from recommender.mood_engine import MoodRecommender
from emotion.mood_analyzer import MoodAnalyzer

app = Flask(__name__)
app.secret_key = "mood_bite_secret_key_2026"
app.config.from_object("config")

# Initialize database
Database.init()

# Initialize engines
recommender = MoodRecommender()
analyzer = MoodAnalyzer()

@app.route("/")
def home():
    mood = request.args.get("mood", "comforting")
    # Get recommendations based on mood
    recommended_df = recommender.recommend_by_mood(mood, n=12)
    
    # Convert dataframe to list of objects for template
    products = []
    for _, row in recommended_df.iterrows():
        products.append({
            'id': row['ID'],
            'name': row['NAME'],
            'price': row['PRICE'],
            'description': row['DESCRIPTION'],
            'image': row['IMAGE'],
            'tags': row['TAGS']
        })
    
    return render_template("index.html", 
                           products=products, 
                           current_mood=mood)

@app.route("/detect_mood")
def detect_mood():
    # In a real production scenario, we'd handle camera stream
    # For now, we simulate with the analyzer
    mood = analyzer.get_mood_from_webcam()
    
    # Map raw emotions to food moods
    mood_map = {
        'happy': 'happy',
        'sad': 'comforting',
        'angry': 'healthy',
        'surprise': 'energetic',
        'fear': 'comforting',
        'disgust': 'healthy',
        'neutral': 'balanced'
    }
    
    mapped_mood = mood_map.get(mood, 'comforting')
    return jsonify({"mood": mapped_mood, "raw": mood})

@app.route("/scanner")
def scanner():
    return render_template("scanner.html")

@app.route("/analyze_frame", methods=["POST"])
def analyze_frame():
    data = request.json
    if not data or "image" not in data:
        return jsonify({"error": "No image data"}), 400
    
    frame = analyzer.decode_base64_image(data["image"])
    if frame is None:
        return jsonify({"error": "Failed to decode image"}), 400
    
    mood = analyzer.analyze_image(frame)
    
    # Map raw emotions to food moods
    mood_map = {
        'happy': 'happy',
        'sad': 'comforting',
        'angry': 'healthy',
        'surprise': 'energetic',
        'fear': 'comforting',
        'disgust': 'healthy',
        'neutral': 'balanced'
    }
    
    mapped_mood = mood_map.get(mood, 'comforting')
    return jsonify({"mood": mapped_mood, "raw": mood})

# Register blueprints
app.register_blueprint(user_blueprint, url_prefix="/user")
app.register_blueprint(product_blueprint, url_prefix="/product")
app.register_blueprint(rating_blueprint, url_prefix="/rating")

if __name__ == "__main__":
    app.run(debug=True)