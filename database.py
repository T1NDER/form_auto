from flask_sqlalchemy import SQLAlchemy
from datetime import datetime


db = SQLAlchemy()


class Users(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    password = db.Column(db.String(120), nullable=False)
    role = db.Column(db.String(20), nullable=False, default='user')
    is_blocked = db.Column(db.Boolean, default=False)
    login_attempts = db.Column(db.Integer, default=0)
    last_login_attempt = db.Column(db.DateTime)
    created_at = db.Column(db.DateTime, default=datetime.now)
    
    
    def __repr__(self):
        return f'<User {self.username}, Role: {self.role}>'


def init_db(app):
    db.init_app(app)
    with app.app_context():
        db.create_all()
        print("База данных создана!")
        create_default_users()


def add_user(username, password, role='user'):
    try:
        if Users.query.filter_by(username=username).first():
            print(f"Пользователь {username} уже существует!")
            return False
        else: 
            new_user = Users(username=username, password=password, role=role)
            db.session.add(new_user)
            db.session.commit()
            print(f"Пользователь {username} успешно добавлен!")
            return True
    except Exception as e:
        db.session.rollback()
        print(f"Ошибка при добавлении пользователя: {e}")
        return False


def create_default_users():
    default_users = [
        {'username': 'Leonid', 'password': 'Lenya123', 'role': 'admin'},
        {'username': 'Demyan', 'password': 'Dema123', 'role': 'user'},
        {'username': 'Misha', 'password': 'Mishka123', 'role': 'user'}
    ]
    
    
    for user_data in default_users:
        add_user(**user_data)