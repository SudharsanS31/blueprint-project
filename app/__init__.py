import logging
import os
from flask import Flask
from flask_cors import CORS
from dotenv import load_dotenv

from app.errors import register_error_handlers
from app.uploads import upload_bp

load_dotenv()

def create_app():

    app = Flask(__name__)

    # =========================
    # 🔥 DEPLOYMENT SAFE SETUP
    # =========================

    # Create required folders (IMPORTANT for Render)
    os.makedirs("logs", exist_ok=True)
    os.makedirs("uploads", exist_ok=True)

    # Logging setup (safe path)
    log_file = os.path.join("logs", "app.log")

    logging.basicConfig(
        filename=log_file,
        level=logging.INFO,
        format="%(asctime)s %(levelname)s: %(message)s"
    )

    # =========================
    # CONFIG
    # =========================
    CORS(app)

    app.config["SECRET_KEY"] = os.getenv("SECRET_KEY")
    app.config["JWT_SECRET_KEY"] = os.getenv("JWT_SECRET_KEY")
    app.config["MAX_CONTENT_LENGTH"] = 5 * 1024 * 1024
    app.config["UPLOAD_FOLDER"] = "uploads"

    # =========================
    # BLUEPRINTS
    # =========================
    from app.routes import main_bp
    from app.auth import auth_bp

    app.register_blueprint(main_bp)
    app.register_blueprint(auth_bp, url_prefix="/auth")
    app.register_blueprint(upload_bp, url_prefix="/upload")

    # Error handlers
    register_error_handlers(app)

    return app