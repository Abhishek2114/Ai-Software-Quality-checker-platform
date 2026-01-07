#!/bin/bash
# Run script for AI-Driven SQA Platform

echo "AI-Driven SQA Platform - Setup and Run"
echo "======================================"

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
fi

echo "Activating virtual environment..."
source venv/bin/activate

echo "Installing dependencies..."
pip install -r requirements.txt

echo ""
echo "Starting Flask application..."
echo "The app will be available at http://localhost:5001"
echo "(Port changed to avoid macOS AirPlay Receiver conflicts)"
echo ""
python web_app.py
