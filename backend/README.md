# Chronoquest API - Postman Testing Guide

This document contains all available API endpoints for testing with Postman.

## Base URL

```
http://localhost:8000
```

---

## Authentication

Most endpoints require a Bearer token. After logging in, include the token in the Authorization header:

```
Authorization: Bearer <your_access_token>
```

---

## API Endpoints

### 🏥 Health Check

| Method | Endpoint | Auth Required | Description |
|--------|----------|---------------|-------------|
| GET | `/` | ❌ No | Health check and seed database |

**Response:**
```json
{
  "status": "ok",
  "message": "Chronoquest API"
}
```

---

### 🔐 Authentication Routes

#### 1. Register Player

| Method | Endpoint | Auth Required |
|--------|----------|---------------|
| POST | `/auth/register` | ❌ No |

**Request Body:**
```json
{
  "username": "string",
  "email": "user@example.com",
  "password": "string"
}
```

**Response (201 Created):**
```json
{
  "id": 1,
  "username": "string",
  "email": "user@example.com",
  "created_at": "2024-01-01T00:00:00.000Z"
}
```

---

#### 2. Login Player

| Method | Endpoint | Auth Required |
|--------|----------|---------------|
| POST | `/auth/login` | ❌ No |

**Request Body:**
```json
{
  "username": "string",
  "password": "string"
}
```

**Response (200 OK):**
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer"
}
```

---

### 👤 Player Routes

#### 3. Get Current Player Info

| Method | Endpoint | Auth Required |
|--------|----------|---------------|
| GET | `/player/me` | ✅ Yes |

**Headers:**
```
Authorization: Bearer <access_token>
```

**Response (200 OK):**
```json
{
  "id": 1,
  "username": "string",
  "email": "user@example.com",
  "created_at": "2024-01-01T00:00:00.000Z"
}
```

---

#### 4. Get Current Player Stats

| Method | Endpoint | Auth Required |
|--------|----------|---------------|
| GET | `/player/me/stats` | ✅ Yes |

**Headers:**
```
Authorization: Bearer <access_token>
```

**Response (200 OK):**
```json
{
  "id": 1,
  "username": "string",
  "total_games": 5,
  "total_correct_answers": 42,
  "total_questions_answered": 50,
  "high_score": 420,
  "accuracy": 0.84
}
```

---

#### 5. Get Player Stats by ID

| Method | Endpoint | Auth Required |
|--------|----------|---------------|
| GET | `/player/stats/{player_id}` | ✅ Yes |

**Path Parameters:**
- `player_id` (integer) - The ID of the player

**Headers:**
```
Authorization: Bearer <access_token>
```

**Response (200 OK):**
```json
{
  "id": 1,
  "username": "string",
  "total_games": 5,
  "total_correct_answers": 42,
  "total_questions_answered": 50,
  "high_score": 420,
  "accuracy": 0.84
}
```

---

### ❓ Questions Routes

#### 6. Get Questions by Category

| Method | Endpoint | Auth Required |
|--------|----------|---------------|
| GET | `/questions/{category}` | ✅ Yes |

**Path Parameters:**
- `category` (string) - Category name (e.g., "world_history", "ancient", "medieval")

**Query Parameters:**
- `difficulty` (optional) - Difficulty level: `easy`, `medium`, or `hard`
- `limit` (optional, default: 10, max: 50) - Maximum number of questions to return

**Headers:**
```
Authorization: Bearer <access_token>
```

**Example Request:**
```
GET /questions/world_history?difficulty=medium&limit=5
```

**Response (200 OK):**
```json
{
  "category": "world_history",
  "questions": [
    {
      "id": 1,
      "category": "world_history",
      "difficulty": "medium",
      "text": "What year did World War I begin?",
      "option_a": "1912",
      "option_b": "1914",
      "option_c": "1916",
      "option_d": "1918"
    }
  ]
}
```

---

### 🎮 Game Routes

#### 7. Submit Answer

| Method | Endpoint | Auth Required |
|--------|----------|---------------|
| POST | `/game/submit-answer` | ✅ Yes |

**Headers:**
```
Authorization: Bearer <access_token>
```

**Request Body:**
```json
{
  "question_id": 1,
  "selected_option": "A",
  "session_code": "ABC123"  // Optional - for multiplayer sessions
}
```

**Notes:**
- `selected_option` must be one of: `A`, `B`, `C`, `D`
- `session_code` is optional. If omitted, a private session is created.

**Response (200 OK):**
```json
{
  "correct": true,
  "correct_option": "B",
  "new_score": 10,
  "questions_answered": 1,
  "correct_answers": 1
}
```

---

### 🏆 Leaderboard Routes

#### 8. Get Leaderboard

| Method | Endpoint | Auth Required |
|--------|----------|---------------|
| GET | `/leaderboard` | ✅ Yes |

**Headers:**
```
Authorization: Bearer <access_token>
```

**Response (200 OK):**
```json
{
  "entries": [
    {
      "player_id": 1,
      "username": "top_player",
      "high_score": 1000
    },
    {
      "player_id": 2,
      "username": "second_player",
      "high_score": 800
    }
  ]
}
```

---

## Quick Reference Table

| # | Method | Endpoint | Auth | Description |
|---|--------|----------|------|-------------|
| 1 | GET | `/` | ❌ | Health check |
| 2 | POST | `/auth/register` | ❌ | Register new player |
| 3 | POST | `/auth/login` | ❌ | Login and get token |
| 4 | GET | `/player/me` | ✅ | Get current player info |
| 5 | GET | `/player/me/stats` | ✅ | Get current player stats |
| 6 | GET | `/player/stats/{player_id}` | ✅ | Get player stats by ID |
| 7 | GET | `/questions/{category}` | ✅ | Get questions by category |
| 8 | POST | `/game/submit-answer` | ✅ | Submit an answer |
| 9 | GET | `/leaderboard` | ✅ | Get leaderboard |

---

## Postman Setup Tips

### 1. Create Environment Variables
- `base_url`: `http://localhost:8000`
- `access_token`: (set after login)

### 2. Use Collection Variables
Create a Pre-request Script in your collection to automatically set the token:
```javascript
// After login, run this in Tests tab:
var jsonData = pm.response.json();
pm.environment.set("access_token", jsonData.access_token);
```

### 3. Set Authorization Header
For authenticated endpoints, use:
- Type: Bearer Token
- Token: `{{access_token}}`

---

## Test Data

Test data files are available in the `postman_test_data/` folder for easy import into Postman.

