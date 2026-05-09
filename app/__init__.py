from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager
from sqlalchemy import inspect, text
from config import Config

db = SQLAlchemy()
login_manager = LoginManager()


def ensure_patient_record_columns():
    """Add newly introduced PatientRecord columns for existing SQLite databases."""
    inspector = inspect(db.engine)
    if 'patient_record' not in inspector.get_table_names():
        return

    existing_columns = {column['name'] for column in inspector.get_columns('patient_record')}
    required_columns = {
        'blood_type': 'VARCHAR(5)',
        'contact_number': 'VARCHAR(20)',
        'email': 'VARCHAR(150)',
        'blood_pressure': 'VARCHAR(20)',
        'heart_rate': 'INTEGER'
    }

    for column_name, column_type in required_columns.items():
        if column_name not in existing_columns:
            db.session.execute(text(f'ALTER TABLE patient_record ADD COLUMN {column_name} {column_type}'))
    db.session.commit()


def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    db.init_app(app)
    login_manager.init_app(app)
    login_manager.login_view = 'login'

    from app.routes import bp
    app.register_blueprint(bp)

    with app.app_context():
        db.create_all()
        ensure_patient_record_columns()

    return app