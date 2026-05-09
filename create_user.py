from app import create_app, db
from app.models import User

app = create_app()
with app.app_context():
    # Create a test user
    user = User(username='Dr. John Smith', email='john.smith@hospital.com')
    user.set_password('password123')
    db.session.add(user)
    db.session.commit()
    print(f"User created successfully: {user.username} (ID: {user.id})")
