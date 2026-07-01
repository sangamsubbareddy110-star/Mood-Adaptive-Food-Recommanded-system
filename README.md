# MoodBite AI: Mood-Adaptive Food Recommendation

**Title**: Mood-Adaptive Food Recommendation Using Affective State Analysis and Content-Based Filtering Techniques

This is a research-based B.Tech major project that focuses on personalizing food recommendations by analyzing the user's affective state (mood) and applying content-based filtering techniques.

## Features

- **Affective State Analysis**: Real-time mood detection using facial expression analysis (powered by DeepFace).
- **Mood-Adaptive Recommendations**: Recommendations that change dynamically based on whether you are feeling stressed, happy, tired, or in need of comfort.
- **Content-Based Filtering**: Advanced recommendation engine using TF-IDF vectorization and Cosine Similarity on food tags and descriptions.
- **Premium UI/UX**: A state-of-the-art glassmorphic interface designed with Vanilla CSS for a professional, "production-ready" feel.
- **Interactive Dashboard**: Select your mood manually or let the AI analyze your face to suggest the perfect meal.

## Architecture

1. **Frontend**: Custom Vanilla CSS with glassmorphism, Flask (Jinja2) templates.
2. **Backend**: Flask Web Framework.
3. **Recommendation Engine**: TF-IDF and Cosine Similarity (Scikit-learn).
4. **Mood Detection**: DeepFace (Facial Analysis) and OpenCV.
5. **Database**: SQLite3 with mood-mapped food tags.

## Installation & Setup

1. **Clone the project**:

   ```bash
   git clone <repository-url>
   cd product_recommendation
   ```

2. **Create a virtual environment**:

   ```bash
   python -m venv venv
   .\venv\Scripts\activate
   ```

3. **Install dependencies**:

   ```bash
   pip install -r requirements.txt
   ```

   _Note: Includes Flask, Pandas, Scikit-learn, DeepFace, OpenCV, etc._

4. **Update the database (one-time)**:

   ```bash
   python update_db_tags.py
   ```

5. **Run the application**:

   ```bash
   python app.py
   ```

6. **View the app**:
   Navigate to `http://127.0.0.1:5000`

## Research Context

This project explores the intersection of **Affective Computing** and **Information Retrieval**. By mapping human emotions to nutritional and sensory food characteristics, the system provides a more "human-centric" recommendation experience compared to traditional collaborative filtering.

---

**Author**: B.Tech Major Project Team
**Supervisor**: Research Faculty
