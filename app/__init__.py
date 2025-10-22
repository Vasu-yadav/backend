import logging
from logging.handlers import TimedRotatingFileHandler
import os
from flask import Flask
from flask_cors import CORS
from .api.remove import remove_bp

def create_app():
    """
    Creates and configures a Flask application.
    """
    app = Flask(__name__)
    CORS(app)  # Enable CORS for all routes

    # Logging configuration
    if not os.path.exists('logs'):
        os.makedirs('logs')
    
    handler = TimedRotatingFileHandler('logs/app.log', when='midnight', interval=1, backupCount=7)
    handler.setLevel(logging.INFO)
    handler.setFormatter(logging.Formatter(
        '%(asctime)s %(levelname)s: %(message)s [in %(pathname)s:%(lineno)d]'
    ))
    
    app.logger.addHandler(handler)
    app.logger.setLevel(logging.INFO)
    app.logger.info('Flask app started')

    # Register blueprints
    app.register_blueprint(remove_bp)

    return app
