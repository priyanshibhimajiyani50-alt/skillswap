"""
Flask extensions initialization
This file holds all extension instances to avoid circular imports
"""
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager

# Initialize extensions
db = SQLAlchemy()
login_manager = LoginManager()
