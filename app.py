
from flask import Flask, render_template, jsonify
import json
from pathlib import Path

app = Flask(__name__)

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

if __name__ == "__main__":
    app.run(debug=True)
