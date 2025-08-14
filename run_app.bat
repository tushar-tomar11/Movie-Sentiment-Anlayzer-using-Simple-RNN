@echo off
echo 🎬 Movie Sentiment Analyzer Launcher
echo ========================================
echo.

REM Check if Python is available
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python is not installed or not in PATH
    echo Please install Python and try again
    pause
    exit /b 1
)

REM Check if model file exists
if exist "simpleRNN.h5" (
    echo ✅ Model file found! Running full AI version...
    echo 📊 This version uses the trained neural network for real sentiment analysis.
    set APP_FILE=main.py
) else (
    echo ⚠️  Model file not found. Running demo version...
    echo 🎭 This version simulates AI analysis for demonstration purposes.
    echo 💡 To use the full version, ensure 'simpleRNN.h5' is in the current directory.
    set APP_FILE=main_demo.py
)

echo.
echo 🎯 Launching: %APP_FILE%
echo 🌐 The app will open in your default web browser.
echo ⏹️  Press Ctrl+C to stop the application.
echo ----------------------------------------
echo.

REM Run the Streamlit app
python -m streamlit run %APP_FILE%

pause
