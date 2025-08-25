from flask import Flask
from .users import users_bp


def init_blueprints(app: Flask):
    app.register_blueprint(users_bp, url_prefix="/users")
