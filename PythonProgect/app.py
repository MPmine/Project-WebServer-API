from flask import Flask
from models import db
from routes import init_routes
from api import init_api
import os


def create_app():
    app = Flask(__name__)
    app.config['SECRET_KEY'] = 'your-secret-key-here'
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

    db.init_app(app)
    with app.app_context():
        db.create_all()

    init_routes(app)
    init_api(app)
    return app


if __name__ == '__main__':
    app = create_app()
    app.run(debug=True)
