import os
from flask import Flask
from dotenv import load_dotenv # <-- Make sure this is imported
from flask import Blueprint

# Define your main blueprint
main_bp = Blueprint('main', __name__)

# Import routes here if you have them in a separate routes.py file
# For example: from app.main import routes
# (The 'routes' module would contain your @main_bp.route(...) definitions)

# ... (other imports you might have, like SQLAlchemy, LoginManager etc.)

def create_app():
    app = Flask(__name__)

    # Load environment variables (make sure this is called)
    load_dotenv()

    # Set secret key from environment variable (or generate if not set)
    app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', os.urandom(24).hex())
    # You might also have this from a separate config object:
    # app.config.from_object('config.Config') # if you have a config.py

    # Load Google Client ID from environment variable
    app.config['GOOGLE_CLIENT_ID'] = os.getenv('GOOGLE_CLIENT_ID') # <--- Make sure this line exists!

    # --- Database configuration (example, yours might be different) ---
    # app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///site.db'
    # app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    # db.init_app(app) # if db is initialized here

    # --- Register Blueprints ---
    # Example: from app.authentication import auth_bp
    # app.register_blueprint(auth_bp)
    # ... rest of your blueprint registrations

    # --- Initialize extensions (if you have them) ---
    # login_manager.init_app(app)
    # migrate.init_app(app, db) # if Flask-Migrate is here

    return app