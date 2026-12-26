from flask import Flask


def create_app():
    app = Flask(__name__)

    from app.routes import main, register_routes
    register_routes()
    app.register_blueprint(main)

    return app
