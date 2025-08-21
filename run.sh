#!/bin/bash

# Sign Language Detector - Startup Script

echo "🤟 Starting Sign Language Detector..."
echo "====================================="

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "❌ Virtual environment not found!"
    echo "Please run: python3.11 -m venv venv"
    exit 1
fi

# Activate virtual environment
echo "📦 Activating virtual environment..."
source venv/bin/activate

# Check if dependencies are installed
python -c "import flask, cv2, mediapipe" 2>/dev/null
if [ $? -ne 0 ]; then
    echo "📥 Installing dependencies..."
    pip install -r requirements.txt
fi

# Start the application
echo "🚀 Starting web server..."
echo "📱 Open your browser and go to: http://localhost:8080"
echo "💡 Press Ctrl+C to stop the server"
echo ""
python app.py