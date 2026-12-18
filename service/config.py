"""Global configuration for the Customer Accounts microservice."""

import os

BASEDIR = os.path.abspath(os.path.dirname(__file__))
DEFAULT_DB_PATH = os.path.join(os.path.dirname(BASEDIR), "accounts.db")

DATABASE_URI = os.getenv("DATABASE_URI", f"sqlite:///{DEFAULT_DB_PATH}")
SECRET_KEY = os.getenv("SECRET_KEY", "dev-secret-key-change-in-production")
SQLALCHEMY_DATABASE_URI = DATABASE_URI
SQLALCHEMY_TRACK_MODIFICATIONS = False

FORCE_HTTPS = os.getenv("FORCE_HTTPS", "True").lower() == "true"
