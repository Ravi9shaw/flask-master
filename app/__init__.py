from flask import Flask
from config import config
from app.extensions import db,migrate

def create_app(config_name='default'):
    app = Flask(__name__)
    app.config.from_object(config[config_name])

    db.init_app(app)
    migrate.init_app(app, db)

    from app.models import User
    from app.routes.user import user_bp
    app.register_blueprint(user_bp)

    return app
