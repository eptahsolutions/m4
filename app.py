from flask import Flask, jsonify, render_template
from flask_cors import CORS
from config import Config
from routes import api_bp

def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)

    # Enable CORS for all routes (important for client-side API calls)
    CORS(app)

    # Register API blueprint with a URL prefix
    app.register_blueprint(api_bp, url_prefix='/api')

    # Root route to serve the frontend interface
    @app.route('/')
    def index():
        return render_template('index.html')

    # Custom 404 handler
    @app.errorhandler(404)
    def not_found(error):
        return jsonify({
            "status": "error",
            "message": "Resource not found"
        }), 404

    return app

if __name__ == '__main__':
    app = create_app()
    print(f"Starting The Retro Barber (TRB) Server on http://{app.config['HOST']}:{app.config['PORT']}...")
    app.run(host=app.config['HOST'], port=app.config['PORT'], debug=app.config['DEBUG'])
