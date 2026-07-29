from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

db = SQLAlchemy()
class Admin(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(100), unique=True, nullable=False)
    password = db.Column(db.String(200), nullable=False)


class Record(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    phone = db.Column(db.String(20), unique=True, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)


class DuplicateLog(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    attempted_name = db.Column(db.String(100))
    attempted_email = db.Column(db.String(120))
    attempted_phone = db.Column(db.String(20))
    conflict_field = db.Column(db.String(50))
    attempted_at = db.Column(db.DateTime, default=datetime.utcnow)
