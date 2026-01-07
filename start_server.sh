#!/bin/bash
# Quick start script for AI SQA Platform

cd "$(dirname "$0")"

echo "Starting AI SQA Platform..."
echo ""

# Activate virtual environment if it exists
if [ -d "venv" ]; then
    source venv/bin/activate
fi

# Start the server
python web_app.py
