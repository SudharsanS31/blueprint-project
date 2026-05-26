from flask import Blueprint, jsonify

auth_bp = Blueprint("auth", __name__)

@auth_bp.route("/login")
def login():

    return jsonify({
        "message": "Login route working"
    })
@auth_bp.route("/register")
def register():

    return jsonify({
        "message": "Register route working"
    })