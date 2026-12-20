
from flask import Flask, render_template, jsonify, request
from pymongo import MongoClient
from dotenv import load_dotenv
from pathlib import Path
import json
import os

load_dotenv()

app = Flask(__name__)

# MongoDB Connection
client = MongoClient(os.getenv("MONGO_URI"))
db = client["devops_assignment"]
collection = db["todo_items"]


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/api")
def api():
    file_path = Path(__file__).parent / "data.json"

    with open(file_path, "r") as file:
        data = json.load(file)

    return jsonify(data)

@app.route("/todo")
def todo():
    return render_template("todo.html")

@app.route("/submittodoitem", methods=["POST"])
def submit_todo_item():

    item_name = request.form.get("itemName")
    item_description = request.form.get("itemDescription")

    if not item_name or not item_description:
        return jsonify({"error": "All fields are required"}), 400

    collection.insert_one({
        "itemName": item_name,
        "itemDescription": item_description
    })

    return jsonify({
        "message": "To-Do item added successfully"
    }), 201


if __name__ == "__main__":
    app.run(debug=True)
