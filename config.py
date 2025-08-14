"""
Configuration file for Movie Sentiment Analyzer
Contains all the settings and constants used by the application
"""

# Application Settings
APP_NAME = "🎬 Movie Sentiment Analyzer"
APP_VERSION = "1.0.0"
APP_DESCRIPTION = "AI-powered movie review sentiment analysis using deep learning"

# UI Settings
PAGE_ICON = "🎬"
LAYOUT = "wide"
INITIAL_SIDEBAR_STATE = "expanded"

# Model Settings
MODEL_FILE = "simpleRNN.h5"
MAX_REVIEW_LENGTH = 500
VOCAB_SIZE = 10000
EMBEDDING_DIM = 128
RNN_UNITS = 128

# Sentiment Thresholds
POSITIVE_THRESHOLD = 0.5
CONFIDENCE_HIGH = 0.8
CONFIDENCE_MEDIUM = 0.6

# Sample Reviews for Demo
SAMPLE_REVIEWS = [
    "This movie was absolutely fantastic! The acting was superb and the plot was engaging.",
    "Terrible film. Boring plot and bad acting. Waste of time.",
    "An amazing cinematic experience with stunning visuals and great storytelling.",
    "The movie was okay, nothing special but not bad either.",
    "Outstanding performance by the cast. Highly recommended!"
]

# Positive Keywords for Demo Analysis
POSITIVE_KEYWORDS = [
    'amazing', 'fantastic', 'brilliant', 'excellent', 'outstanding', 
    'superb', 'wonderful', 'great', 'good', 'love', 'enjoyed', 
    'beautiful', 'stunning', 'perfect', 'best', 'awesome', 'incredible',
    'masterpiece', 'phenomenal', 'spectacular', 'magnificent', 'splendid'
]

# Negative Keywords for Demo Analysis
NEGATIVE_KEYWORDS = [
    'terrible', 'awful', 'horrible', 'bad', 'worst', 'disappointing',
    'boring', 'waste', 'poor', 'hate', 'dislike', 'dull', 'mediocre',
    'atrocious', 'dreadful', 'abysmal', 'lousy', 'pathetic', 'unwatchable'
]

# Color Schemes
COLORS = {
    'primary': '#1e3c72',
    'secondary': '#2a5298',
    'accent': '#667eea',
    'positive': '#4CAF50',
    'negative': '#f44336',
    'warning': '#ff9800',
    'info': '#2196F3'
}

# CSS Classes
CSS_CLASSES = {
    'main_header': 'main-header',
    'movie_card': 'movie-card',
    'sentiment_positive': 'sentiment-positive',
    'sentiment_negative': 'sentiment-negative',
    'demo_notice': 'demo-notice'
}

# File Paths
PATHS = {
    'model': 'simpleRNN.h5',
    'requirements': 'requirements.txt',
    'readme': 'README.md',
    'main_app': 'main.py',
    'demo_app': 'main_demo.py'
}

# Error Messages
ERROR_MESSAGES = {
    'model_not_found': "Model file 'simpleRNN.h5' not found. Please ensure it's in the current directory.",
    'model_load_error': "Error loading model: {}",
    'preprocessing_error': "Error preprocessing text: {}",
    'prediction_error': "Error predicting sentiment: {}",
    'dependency_error': "Required dependencies not installed. Please run 'pip install -r requirements.txt'"
}

# Success Messages
SUCCESS_MESSAGES = {
    'model_loaded': "Model loaded successfully!",
    'analysis_complete': "Analysis completed successfully!",
    'app_started': "Application started successfully!"
}

# Validation Rules
VALIDATION = {
    'min_review_length': 10,
    'max_review_length': 1000,
    'min_confidence': 0.0,
    'max_confidence': 1.0
}
