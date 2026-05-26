from flask import jsonify

def register_error_handlers(app):

    @app.errorhandler(404)
    def not_found(error):

        return jsonify({
            "error": "Route not found"
        }), 404
    @app.errorhandler(500)
    def internal_error(error):

        return jsonify({
            "error": "Internal server error"
        }), 500
    
    @app.errorhandler(413)
    def file_too_large(error):

        return jsonify({
            "error": "File is too large"
        }), 413