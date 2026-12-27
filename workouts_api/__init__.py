import os
from dotenv import load_dotenv
from flask import Flask
from workouts_api.extensions import db, migrate

load_dotenv()

from workouts_api.config import (
    DevelopmentConfig,
    TestingConfig,
    ProductionConfig
)


def create_app(config_name=None):
    app = Flask(__name__)

    config_name = config_name or os.environ.get(
        "APP_CONFIG", "development"
    )

    config_map = {
        "development": DevelopmentConfig,
        "testing": TestingConfig,
        "production": ProductionConfig
    }

    app.config.from_object(config_map[config_name])

    db.init_app(app)
    migrate.init_app(app, db)

    from workouts_api.routes import main_bp
    app.register_blueprint(main_bp)

    return app