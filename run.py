import sys
import os

# Add the directory containing 'app' to the Python path
# This ensures that 'from app import create_app' can find your 'app' package.
# Assuming 'run.py' is in the same directory as the 'app' folder.
sys.path.insert(0, os.path.abspath(os.path.dirname(__file__)))

from app import create_app
from app import db # Assuming db is also defined in app/__init__.py and should be imported
from flask_cors import CORS # Add this import
app = create_app()

if __name__ == "__main__":
    # If using Flask-Migrate, DO NOT call db.create_all() here.
    # Database schema management should be handled by 'flask db upgrade'.
    # with app.app_context():
    #     db.create_all() # <-- REMOVE OR COMMENT OUT THIS BLOCK

    app.run(debug=True, port=9000)
    