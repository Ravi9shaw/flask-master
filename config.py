import os

class Config:
    JWT_SECRET_KEY = os.environ.get('JWT_SECRET_KEY') or 'jwt-secret-change-in-production'
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'dev-key-change-in-production'
    DEBUG = False

class DevelopmentConfig(Config):
    DEBUG = True
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL') or \
        'postgresql://dev@localhost:5432/test'
    SQLALCHEMY_TRACK_MODIFICATIONS = False

class ProductionConfig(Config):
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL') or  'postgresql://dev@localhost:5432/test'
    SQLALCHEMY_TRACK_MODIFICATIONS = False

config = { 'development': DevelopmentConfig, 'production': ProductionConfig,
    'default': DevelopmentConfig
}



