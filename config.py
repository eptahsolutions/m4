import os

class Config:
    """Base configuration settings for Flask."""
    SECRET_KEY = os.environ.get('SECRET_KEY', 'retro-barber-secret-key-1970s')
    DEBUG = True
    PORT = int(os.environ.get('PORT', 5000))
    HOST = os.environ.get('HOST', '127.0.0.1')
