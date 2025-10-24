from app import db
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime

class User(db.Model):
    __tablename__ = 'Users'

    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    password_hash = db.Column(db.String(128), nullable=False)
    
    profiles = db.relationship('Profile', backref='user', uselist=False, lazy=True)

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)
    
    def check_password(self, password):
        return check_password_hash(self.password_hash, password)
    

class Profile(db.Model):
    __tablename__ = 'Profiles'

    id = db.Column(db.Integer, primary_key=True)

    Q1_answer = db.Column(db.String(250), nullable=False, unique=False)
    Q2_answer = db.Column(db.String(250), nullable=False, unique=False)
    Q3_answer = db.Column(db.String(250), nullable=False, unique=False)
    Q4_answer = db.Column(db.String(250), nullable=False, unique=False)
    Q5_answer = db.Column(db.String(250), nullable=False, unique=False)
    Q6_answer = db.Column(db.String(250), nullable=False, unique=False)

    strengths = db.Column(db.Text)
    improvement_areas = db.Column(db.Text)
    learning_pace = db.Column(db.String(50))
    motivation_factors = db.Column(db.Text)

    learning_style = db.Column(db.String(50))
    understanding_level = db.Column(db.String(50))
    cognitive_level = db.Column(db.String(50))
    attention_span = db.Column(db.String(50))
    problem_solving_style = db.Column(db.String(50))
    recommended_learning_methods = db.Column(db.Text)

    ai_analysis_timestamp = db.Column(db.DateTime)
    ai_model_used = db.Column(db.String(50), default='Deepseek-R1')

    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    user_id = db.Column(db.Integer, db.ForeignKey('Users.id'), nullable=False, unique=True)
