from flask import Flask
from config import config
from app.extensions import db,migrate,jwt

def create_app(config_name='default'):
    app = Flask(__name__)
    app.config.from_object(config[config_name])

    db.init_app(app)
    migrate.init_app(app, db)
    jwt.init_app(app)

    from app.models import User
    from app.routes.user import user_bp
    app.register_blueprint(user_bp)

    from app.routes.auth import auth_bp
    app.register_blueprint(auth_bp)
    from app.routes.views import views_bp
    app.register_blueprint(views_bp)
    return app
