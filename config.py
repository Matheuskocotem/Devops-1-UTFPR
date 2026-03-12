import os
from flask_appbuilder.security.manager import AUTH_DB

# Base directory
basedir = os.path.abspath(os.path.dirname(__file__))

# Database configuration
SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL') or \
    'postgresql://librarytech:librarytech123@postgres:5432/librarytech_db'
SQLALCHEMY_TRACK_MODIFICATIONS = False

# Flask-AppBuilder configuration
APP_NAME = "LibraryTech Solutions"
APP_THEME = "cerulean.css"  # Blue theme
APP_ICON = "/static/img/logo.png"

# Security
AUTH_TYPE = AUTH_DB
AUTH_ROLE_ADMIN = 'Admin'
AUTH_ROLE_PUBLIC = 'Public'
AUTH_USER_REGISTRATION = True
AUTH_USER_REGISTRATION_ROLE = "Public"

# Secret key
SECRET_KEY = os.environ.get('SECRET_KEY') or 'dev-secret-key-change-in-production'

# Upload folder
UPLOAD_FOLDER = basedir + '/app/static/uploads/'
IMG_UPLOAD_FOLDER = basedir + '/app/static/uploads/'
IMG_UPLOAD_URL = '/static/uploads/'

# Languages
BABEL_DEFAULT_LOCALE = 'en'
BABEL_DEFAULT_TIMEZONE = 'America/Sao_Paulo'
LANGUAGES = {
    'en': {'flag': 'gb', 'name': 'English'},
    'pt_BR': {'flag': 'br', 'name': 'Português (Brasil)'},
}
