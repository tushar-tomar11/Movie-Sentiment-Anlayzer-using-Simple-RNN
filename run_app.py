#!/usr/bin/env python3
"""
Launcher script for Movie Sentiment Analyzer - Fixed Version
Automatically detects if the model file exists and runs the appropriate version
"""

import os
import subprocess
import sys

def check_model_file():
    """Check if the model file exists"""
    model_file = 'simpleRNN.h5'
    return os.path.exists(model_file)

def run_streamlit_app(app_file):
    """Run the Streamlit application"""
    try:
        print(f"🚀 Starting {app_file}...")
        subprocess.run([sys.executable, "-m", "streamlit", "run", app_file], check=True)
    except subprocess.CalledProcessError as e:
        print(f"❌ Error running Streamlit app: {e}")
    except KeyboardInterrupt:
        print("\n👋 Application stopped by user")
    except Exception as e:
        print(f"❌ Unexpected error: {e}")

def main():
    """Main launcher function"""
    print("🎬 Movie Sentiment Analyzer Launcher - Fixed Version")
    print("=" * 50)
    
    # Check if model file exists
    if check_model_file():
        print("✅ Model file found! Running full AI version...")
        print("📊 This version uses the trained neural network for real sentiment analysis.")
        app_file = "main.py"
    else:
        print("⚠️  Model file not found. Running demo version...")
        print("🎭 This version simulates AI analysis for demonstration purposes.")
        print("💡 To use the full version, ensure 'simpleRNN.h5' is in the current directory.")
        app_file = "main_demo.py"
    
    print(f"\n🎯 Launching: {app_file}")
    print("🌐 The app will open in your default web browser.")
    print("⏹️  Press Ctrl+C to stop the application.")
    print("-" * 50)
    
    # Run the appropriate app
    run_streamlit_app(app_file)

if __name__ == "__main__":
    main()
