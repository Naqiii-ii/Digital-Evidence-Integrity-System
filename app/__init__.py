from flask import Flask
from app.models import init_db

def create_app():
    app = Flask(__name__, template_folder="../templates")

    app.config["SECRET_KEY"] = "development-secret-key"

    init_db()

    from app.routes import main
    app.register_blueprint(main)

    return app
