import os

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'churn-app-secret-key-2025'
    SQLALCHEMY_DATABASE_URI = 'sqlite:///churn.db'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    DEBUG = True
