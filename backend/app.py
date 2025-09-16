from flask import Flask, jsonify, request
from flask_restful import Api, Resource
from flask_jwt_extended import JWTManager, create_access_token, jwt_required
from flask_cors import CORS
from pymongo import MongoClient
import datetime

# Initialize Flask app
app = Flask(__name__)
CORS(app)  # Enable Cross-Origin Resource Sharing
api = Api(app)

# JWT Configuration
app.config["JWT_SECRET_KEY"] = "your_secret_key"  # Replace with a secure key
jwt = JWTManager(app)

# MongoDB Configuration
client = MongoClient("mongodb://localhost:27017/")  # Replace with your MongoDB URI
db = client["puzzle_guess"]

# Routes
class UserRegistration(Resource):
    def post(self):
        data = request.get_json()
        username = data.get("username")
        password = data.get("password")

        # Check if user already exists
        if db.users.find_one({"username": username}):
            return {"message": "User already exists"}, 400

        # Create new user
        db.users.insert_one({"username": username, "password": password, "membership": "free"})
        return {"message": "User registered successfully"}, 201


class UserLogin(Resource):
    def post(self):
        data = request.get_json()
        username = data.get("username")
        password = data.get("password")

        # Authenticate user
        user = db.users.find_one({"username": username, "password": password})
        if not user:
            return {"message": "Invalid credentials"}, 401

        # Generate JWT token
        access_token = create_access_token(identity=username, expires_delta=datetime.timedelta(days=1))
        return {"access_token": access_token}, 200


class PuzzleList(Resource):
    @jwt_required()
    def get(self):
        puzzles = list(db.puzzles.find({}, {"_id": 0}))  # Exclude MongoDB's _id field
        return {"puzzles": puzzles}, 200


class SubmitUGC(Resource):
    @jwt_required()
    def post(self):
        data = request.get_json()
        content = data.get("content")
        username = data.get("username")

        # Save UGC to the database
        db.ugc.insert_one({"username": username, "content": content, "timestamp": datetime.datetime.now()})
        return {"message": "Content submitted successfully"}, 201


# Add routes to the API
api.add_resource(UserRegistration, "/register")
api.add_resource(UserLogin, "/login")
api.add_resource(PuzzleList, "/puzzles")
api.add_resource(SubmitUGC, "/ugc")

# Run the app
if __name__ == "__main__":
    app.run(debug=True)