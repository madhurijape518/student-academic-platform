from flask import Blueprint

main = Blueprint("main", __name__)


def register_routes():
    from app.routes import api
    return api
