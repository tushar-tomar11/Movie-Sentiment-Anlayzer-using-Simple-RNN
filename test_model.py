#!/usr/bin/env python3
"""
Test script for the Movie Sentiment Analyzer
This script tests the model loading and prediction functionality
"""

import numpy as np
import tensorflow as tf
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing import sequence
from tensorflow.keras.datasets import imdb

def test_model():
    """Test the model loading and prediction"""
    print("🎬 Testing Movie Sentiment Analyzer Model...")
    print("=" * 50)
    
    try:
        # Test 1: Load word index
        print("📚 Loading IMDB word index...")
        word_index = imdb.get_word_index()
        print(f"✅ Word index loaded successfully! Vocabulary size: {len(word_index)}")
        
        # Test 2: Load model
        print("\n🤖 Loading pre-trained model...")
        model = load_model('simpleRNN.h5')
        print("✅ Model loaded successfully!")
        print(f"📊 Model summary:")
        model.summary()
        
        # Test 3: Test preprocessing
        print("\n🔧 Testing preprocessing function...")
        test_reviews = [
            "This movie was absolutely fantastic!",
            "Terrible film, waste of time.",
            "An amazing cinematic experience.",
            "The movie was okay, nothing special."
        ]
        
        for i, review in enumerate(test_reviews, 1):
            print(f"\n📝 Test Review {i}: '{review}'")
            
            # Preprocess
            words = review.lower().split()
            encoded_review = []
            for word in words:
                if word in word_index:
                    encoded_review.append(word_index[word] + 3)
                else:
                    encoded_review.append(2)  # Unknown word token
            
            padded_review = sequence.pad_sequences([encoded_review], maxlen=500, padding='pre')
            print(f"   Encoded length: {len(encoded_review)}")
            print(f"   Padded shape: {padded_review.shape}")
            
            # Predict
            prediction = model.predict(padded_review, verbose=0)
            sentiment = 'positive' if prediction[0][0] > 0.5 else 'negative'
            confidence = prediction[0][0] if sentiment == 'positive' else 1 - prediction[0][0]
            
            print(f"   Sentiment: {sentiment}")
            print(f"   Confidence: {confidence:.1%}")
            print(f"   Raw Score: {prediction[0][0]:.3f}")
        
        print("\n🎉 All tests passed successfully!")
        print("✅ The model is ready to use!")
        
    except FileNotFoundError:
        print("❌ Error: 'simpleRNN.h5' model file not found!")
        print("   Please ensure the model file is in the current directory.")
    except Exception as e:
        print(f"❌ Error during testing: {str(e)}")
        print("   Please check your installation and dependencies.")

if __name__ == "__main__":
    test_model()
