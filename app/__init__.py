from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager
from .models import db, User
from .routes import main_bp
from .auth import auth_bp
from config import Config


login_manager = LoginManager()
login_manager.login_view = "auth.login"


@login_manager.user_loader
def load_user(user_id):
    return db.session.get(User, int(user_id))


def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    db.init_app(app)
    login_manager.init_app(app)

    # Register blueprints
    app.register_blueprint(auth_bp)
    app.register_blueprint(main_bp)

    # CLI command to init the database and seed an admin
    @app.cli.command("db-init")
    def db_init_command():  # type: ignore[func-returns-value]
        from werkzeug.security import generate_password_hash

        with app.app_context():
            db.create_all()
            # Create default admin if none exists
            if not User.query.filter_by(username="admin").first():
                admin = User(
                    username="admin",
                    role="admin",
                    password_hash=generate_password_hash("admin123"),
                )
                db.session.add(admin)
                db.session.commit()
                print("Created default admin user: admin / admin123")
            else:
                print("Admin user already exists. Skipping seed.")

    return app
