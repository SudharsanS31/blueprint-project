import logging
from flask import Blueprint, request, jsonify, current_app
from werkzeug.utils import secure_filename
import os

ALLOWED_EXTENSIONS = {"pdf", "png", "jpg", "jpeg"}

def allowed_file(filename):

    return "." in filename and \
        filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS

upload_bp = Blueprint("upload", __name__)
@upload_bp.route("/file", methods=["POST"])
def upload_file():

    logging.info("Upload API called")

    # Check if file exists
    if "file" not in request.files:

        return jsonify({
            "error": "No file provided"
        }), 400

    file = request.files["file"]

    # Check empty filename
    if file.filename == "":

        return jsonify({
            "error": "No selected file"
        }), 400

    # Validate file type
    if not allowed_file(file.filename):

        logging.warning("Invalid file type attempted")

        return jsonify({
            "error": "File type not allowed"
        }), 400

    # Secure filename
    filename = secure_filename(file.filename)

    # Create full path
    filepath = os.path.join(
        current_app.config["UPLOAD_FOLDER"],
        filename
    )

    # Save file
    try:

        file.save(filepath)

        logging.info(f"File uploaded: {filename}")

    except Exception as e:

        logging.error(f"Upload failed: {e}")

        return jsonify({
            "error": "File upload failed"
        }), 500

    return jsonify({
        "message": "File uploaded successfully",
        "filename": filename
    })