from flask import Flask, request, jsonify
from flask_cors import CORS
from flask_sqlalchemy import SQLAlchemy
from flask_jwt_extended import JWTManager
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def create_app():
    app = Flask(__name__)
    
    # Configuration
    app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'dev-secret-key')
    app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv('DATABASE_URL', 'sqlite:///crop_advisory.db')
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    app.config['JWT_SECRET_KEY'] = os.getenv('JWT_SECRET_KEY', 'jwt-secret-string')
    
    # Initialize extensions
    CORS(app)
    db = SQLAlchemy(app)
    jwt = JWTManager(app)
    
    # Register blueprints
    from app.routes.auth import auth_bp
    from app.routes.crop import crop_bp
    from app.routes.weather import weather_bp
    from app.routes.soil import soil_bp
    
    app.register_blueprint(auth_bp, url_prefix='/api/auth')
    app.register_blueprint(crop_bp, url_prefix='/api/crop')
    app.register_blueprint(weather_bp, url_prefix='/api/weather')
    app.register_blueprint(soil_bp, url_prefix='/api/soil')
    
    @app.route('/')
    def home():
        return jsonify({
            'message': 'Smart Crop Advisory System API',
            'version': '1.0.0',
            'status': 'active'
        })
    
    return app

if __name__ == '__main__':
    app = create_app()
    app.run(debug=True)