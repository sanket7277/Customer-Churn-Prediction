from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager, UserMixin
from flask_bcrypt import Bcrypt
from datetime import datetime

db = SQLAlchemy()
login_manager = LoginManager()
bcrypt = Bcrypt()


@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))


class User(db.Model, UserMixin):
    __tablename__ = 'users'

    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password = db.Column(db.String(200), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    predictions = db.relationship('PredictionHistory', backref='user', lazy=True)

    def __repr__(self):
        return f'<User {self.username}>'


class PredictionHistory(db.Model):
    __tablename__ = 'prediction_history'

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    predicted_at = db.Column(db.DateTime, default=datetime.utcnow)

    # prediction result
    prediction = db.Column(db.String(20))   # "Churn" or "No Churn"
    probability = db.Column(db.Float)

    # customer features stored as-is
    gender = db.Column(db.String(10))
    senior_citizen = db.Column(db.String(5))
    partner = db.Column(db.String(5))
    dependents = db.Column(db.String(5))
    tenure = db.Column(db.Integer)
    phone_service = db.Column(db.String(5))
    multiple_lines = db.Column(db.String(20))
    internet_service = db.Column(db.String(20))
    online_security = db.Column(db.String(25))
    online_backup = db.Column(db.String(25))
    device_protection = db.Column(db.String(25))
    tech_support = db.Column(db.String(25))
    streaming_tv = db.Column(db.String(25))
    streaming_movies = db.Column(db.String(25))
    contract = db.Column(db.String(20))
    paperless_billing = db.Column(db.String(5))
    payment_method = db.Column(db.String(30))
    monthly_charges = db.Column(db.Float)
    total_charges = db.Column(db.Float)

    def __repr__(self):
        return f'<Prediction {self.id} - {self.prediction}>'
