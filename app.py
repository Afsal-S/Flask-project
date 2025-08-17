from flask import Flask
from routes import main as routes
from models import db  # <-- Add this import

def create_app():
    app = Flask(__name__)
    app.config.from_object('config.Config')

    db.init_app(app)  # <-- Initialize SQLAlchemy with the app

    app.register_blueprint(routes)

    return app

if __name__ == "__main__":
    app = create_app()
    app.run(debug=True)