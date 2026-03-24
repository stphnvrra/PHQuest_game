#!/bin/bash

# Configuration
BACKEND_DIR="./backend"
FRONTEND_DIR="./mobile"

# Function to clean up background processes on exit
cleanup() {
    echo ""
    echo "Shutting down servers..."
    kill $(jobs -p)
    exit
}

# Trap SIGINT (Ctrl+C) and call cleanup
trap cleanup SIGINT

echo "Starting Chronoquest Application..."

# 1. Start Backend
echo "Starting FastAPI Backend..."
cd "$BACKEND_DIR" || exit
source venv/bin/activate
# Run uvicorn in the background
# app.main:app because main.py is inside the app directory
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000 &
cd ..

# 2. Start Frontend
echo "Starting Expo Frontend..."
cd "$FRONTEND_DIR" || exit
# Run expo start in the background
npx expo start &
cd ..

echo "----------------------------------------------------"
echo "Backend is running at http://localhost:8000"
echo "Frontend (Expo) is starting up..."
echo "Press Ctrl+C to stop both servers."
echo "----------------------------------------------------"

# Wait for background processes to finish
wait
