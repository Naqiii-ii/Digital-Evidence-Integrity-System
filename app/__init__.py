
from flask import Flask

from app.models import init_db
from security.key_manager import initialize_keys


def create_app():
    app = Flask(__name__, template_folder="../templates")

    app.config["SECRET_KEY"] = "development-secret-key"

    # Initialize database
    init_db()

    # Initialize AES and RSA keys
    key_status = initialize_keys()

    app.logger.info("Key initialization: %s", key_status)

    # Register application routes
    from app.routes import main
    app.register_blueprint(main)

    return app
