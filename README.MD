# Puzzle Guess

Puzzle Guess is a cultural puzzle-solving app that allows users to explore local culture, hidden spots, and unique stores. The app is built using **Flutter** for the frontend and **Flask** for the backend, with **MongoDB** as the database.

---

## Features
- **User Registration and Login**:
  - Secure authentication with JWT tokens.
  - Passwords are hashed using `bcrypt`.
- **Puzzle List**:
  - Fetch and display puzzles from the backend.
  - Includes hints for solving puzzles.
- **User-Generated Content (UGC)**:
  - Submit content to enrich the app's cultural database (future feature).

---

## Tech Stack
### Frontend:
- **Flutter**: Cross-platform mobile app development.
- **Dart**: Programming language for Flutter.

### Backend:
- **Flask**: Lightweight Python web framework.
- **Flask-RESTful**: For building RESTful APIs.
- **Flask-JWT-Extended**: For secure authentication.
- **MongoDB**: NoSQL database for storing user and puzzle data.

---

## Project Structure



---

## Setup Instructions

### 1. Backend Setup
1. **Install Python Dependencies**:
   Navigate to the `backend` folder and run:
   ```bash
   pip install -r requirements.txt
   Start the Flask Server:

The backend will run on http://127.0.0.1:5000.

MongoDB Setup:

Install MongoDB locally or use MongoDB Atlas.
Create a database named puzzle_guess with collections:
users: For user authentication.
puzzles: For storing puzzle data.

2. Frontend Setup
Install Flutter: Follow the instructions at flutter.dev.

Install Dependencies: Navigate to the puzzle_guess folder and run:
    flutter pub get
Run the App:
    flutter run


- [ ]PUZZLE LIST SCREEN
