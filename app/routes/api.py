from app.routes import main
from flask import jsonify


@main.route("/")
def home():
    return jsonify({
        "message": (
            "Welcome to Enterprise Student Academic "
            "Management Platform"
        ),
        "status": "success"
    })


@main.route("/health")
def health():
    return jsonify({
        "status": "healthy"
    })


@main.route("/students")
def students():
    return jsonify({
        "students": [
            {"id": 1, "name": "Madhuri",
             "course": "AI & Data Science"},
            {"id": 2, "name": "Shweta",
             "course": "Computer Science"}
        ]
    })
