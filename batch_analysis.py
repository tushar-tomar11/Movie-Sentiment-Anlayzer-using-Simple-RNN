#!/usr/bin/env python3
"""
Batch Analysis Script for Movie Sentiment Analyzer
Analyze multiple movie reviews at once for testing and validation
"""

import pandas as pd
import numpy as np
import tensorflow as tf
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing import sequence
from tensorflow.keras.datasets import imdb
import time

def load_model_and_data():
    """Load the model and word index"""
    print("🔄 Loading model and data...")
    word_index = imdb.get_word_index()
    model = load_model('simpleRNN.h5')
    return model, word_index

def preprocess_review(text, word_index):
    """Preprocess a single review"""
    words = text.lower().split()
    encoded_review = []
    for word in words:
        if word in word_index:
            encoded_review.append(word_index[word] + 3)
        else:
            encoded_review.append(2)  # Unknown word token
    
    padded_review = sequence.pad_sequences([encoded_review], maxlen=500, padding='pre')
    return padded_review

def predict_sentiment(review, model, word_index):
    """Predict sentiment of a review"""
    try:
        preprocessed_input = preprocess_review(review, word_index)
        prediction = model.predict(preprocessed_input, verbose=0)
        sentiment = 'positive' if prediction[0][0] > 0.5 else 'negative'
        confidence = prediction[0][0] if sentiment == 'positive' else 1 - prediction[0][0]
        return sentiment, confidence, prediction[0][0]
    except Exception as e:
        print(f"Error processing review: {e}")
        return None, None, None

def batch_analyze_reviews():
    """Analyze multiple reviews in batch"""
    print("🎬 Movie Sentiment Analyzer - Batch Analysis")
    print("=" * 60)
    
    # Sample movie reviews for testing
    sample_reviews = [
        "This movie was absolutely fantastic! The acting was superb and the plot was engaging. Highly recommended!",
        "Terrible film. Boring plot and bad acting. Complete waste of time and money.",
        "An amazing cinematic experience with stunning visuals and great storytelling. The director did an excellent job.",
        "The movie was okay, nothing special but not bad either. Average entertainment.",
        "Outstanding performance by the entire cast. The cinematography was breathtaking and the soundtrack was perfect.",
        "I couldn't believe how bad this movie was. Poor dialogue, weak characters, and a nonsensical plot.",
        "A masterpiece of modern cinema. Every scene was perfectly crafted and the emotional depth was incredible.",
        "Mediocre at best. The story had potential but was poorly executed with weak character development.",
        "Absolutely brilliant! This film exceeded all my expectations. The special effects were groundbreaking.",
        "Disappointing and forgettable. The movie promised so much but delivered very little substance."
    ]
    
    try:
        # Load model
        model, word_index = load_model_and_data()
        print("✅ Model loaded successfully!")
        
        # Analyze reviews
        print(f"\n🔍 Analyzing {len(sample_reviews)} reviews...")
        print("-" * 60)
        
        results = []
        start_time = time.time()
        
        for i, review in enumerate(sample_reviews, 1):
            print(f"\n📝 Review {i}:")
            print(f"   Text: {review[:80]}...")
            
            sentiment, confidence, raw_score = predict_sentiment(review, model, word_index)
            
            if sentiment:
                results.append({
                    'Review_ID': i,
                    'Review_Text': review[:100] + "..." if len(review) > 100 else review,
                    'Sentiment': sentiment,
                    'Confidence': f"{confidence:.1%}",
                    'Raw_Score': f"{raw_score:.3f}"
                })
                
                # Display result
                sentiment_emoji = "🎉" if sentiment == 'positive' else "😞"
                print(f"   {sentiment_emoji} Sentiment: {sentiment}")
                print(f"   📊 Confidence: {confidence:.1%}")
                print(f"   🔢 Raw Score: {raw_score:.3f}")
            else:
                print("   ❌ Error in analysis")
        
        end_time = time.time()
        analysis_time = end_time - start_time
        
        # Create results summary
        print("\n" + "=" * 60)
        print("📊 BATCH ANALYSIS RESULTS")
        print("=" * 60)
        
        # Convert to DataFrame for better display
        df_results = pd.DataFrame(results)
        print(df_results.to_string(index=False))
        
        # Statistics
        print(f"\n📈 Summary Statistics:")
        print(f"   Total Reviews: {len(results)}")
        print(f"   Positive: {len(df_results[df_results['Sentiment'] == 'positive'])}")
        print(f"   Negative: {len(df_results[df_results['Sentiment'] == 'negative'])}")
        print(f"   Analysis Time: {analysis_time:.2f} seconds")
        print(f"   Average Time per Review: {analysis_time/len(results):.2f} seconds")
        
        # Save results to CSV
        output_file = "batch_analysis_results.csv"
        df_results.to_csv(output_file, index=False)
        print(f"\n💾 Results saved to: {output_file}")
        
        print("\n🎉 Batch analysis completed successfully!")
        
    except FileNotFoundError:
        print("❌ Error: 'simpleRNN.h5' model file not found!")
        print("   Please ensure the model file is in the current directory.")
    except Exception as e:
        print(f"❌ Error during batch analysis: {str(e)}")

if __name__ == "__main__":
    batch_analyze_reviews()
