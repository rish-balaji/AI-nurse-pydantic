from flask import Flask
from config import settings
import os


def create_app():
    """Create and configure the Flask application."""
    app = Flask(__name__, template_folder='../templates')
    
    # Configure app
    app.config['SECRET_KEY'] = settings.secret_key
    app.config['UPLOAD_FOLDER'] = settings.upload_folder
    app.config['MAX_CONTENT_LENGTH'] = settings.max_content_length
    
    # Ensure upload directory exists
    os.makedirs(settings.upload_folder, exist_ok=True)
    
    # Register blueprints
    from app.api.patients import patients_bp
    from app.api.assessments import assessments_bp
    from app.api.oura import oura_bp
    from app.api.ai_assessment import ai_assessment_bp
    
    app.register_blueprint(patients_bp, url_prefix='/api/patients')
    app.register_blueprint(assessments_bp, url_prefix='/api/assessments')
    app.register_blueprint(oura_bp, url_prefix='/api/oura')
    app.register_blueprint(ai_assessment_bp, url_prefix='/api/ai-assessment')
    
    return app 