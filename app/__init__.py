from flask import Flask


def create_app():
    """Create the Flask application and register routes."""

    app = Flask(__name__)

    from .routes import main
    app.register_blueprint(main)

    return app
