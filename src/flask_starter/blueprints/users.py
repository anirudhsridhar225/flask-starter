from flask import Blueprint, request, jsonify
import flask_starter.models as models
import flask_starter.schemas as schemas
from flask_starter import db
from pydantic import ValidationError

users_bp = Blueprint("users", __name__)


@users_bp.route("/", methods=["GET"])
def get_users():
    users = models.User.query.all()
    return jsonify([u.to_dict() for u in users])


@users_bp.route("/add", methods=["POST"])
def add_user():
    try:
        data = models.User(**request.json)
    except ValidationError as e:
        return jsonify(e.errors()), 400

    user = models.User(name=data.name)
    db.session.add(user)
    db.session.commit()

    return jsonify(schemas.User.from_orm(user).dict())