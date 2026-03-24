# PHQuest

PHQuest is a full-stack Philippines-themed quiz game application designed for educational and entertainment purposes. It features a robust FastAPI backend and a dynamic mobile frontend built with React Native and Expo, focusing on Philippine Geography, History, and Culture.

## Project Structure

- **`backend/`**: FastAPI application handling game logic, user authentication, and data management.
  - Using SQLite for database storage (`phquest.db`).
  - **Philippines-Specific Questions**: Includes categorized questions (Geography, History, Culture) with varying difficulty levels (Easy, Medium, Hard).
- **`mobile/`**: React Native mobile application built with Expo.
  - Interactive UI for quiz battles themed around Philippine trivia.
  - Secure authentication and player profile management.
- **`start.sh`**: Convenience script to launch both backend and frontend simultaneously.

## Features

- **Thematic Quiz Content**: Dive into the rich history and culture of the Philippines.
- **Categorized Challenges**: Choose from Geography, History, or Culture.
- **Difficulty Levels**: Test your knowledge with Easy, Medium, and Hard questions.
- **User Authentication**: Secure player accounts with JWT-based authentication.
- **Leaderboard**: Compete with other Filipinos and track your ranking globally.
- **Automated Seeding**: Quick setup with a comprehensive set of Philippine trivia.

## Prerequisites

- [Node.js](https://nodejs.org/) (for Expo/Mobile)
- [Python 3.x](https://www.python.org/) (for FastAPI/Backend)
- [Expo Go](https://expo.dev/expo-go) (to run the mobile app on your device)

## Getting Started

### 1. Unified Startup (Recommended)

You can start both the backend and frontend using the provided shell script:

```bash
chmod +x start.sh
./start.sh
```

### 2. Manual Startup

#### Backend
```bash
cd backend
# Create and activate virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
# Install dependencies
pip install -r requirements.txt
# Start the server
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

#### Mobile
```bash
cd mobile
# Install dependencies
npm install
# Start Expo
npx expo start
```

## API Documentation

Once the backend is running, you can access the interactive API documentation at:
- Swagger UI: [http://localhost:8000/docs](http://localhost:8000/docs)
- Redoc: [http://localhost:8000/redoc](http://localhost:8000/redoc)

## License

Private / School Project (4th Year, UFT PHESS)
