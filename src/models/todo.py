from src.extensions import db


class Todo(db.Model):
    """Todo Model"""
    id = db.Column(db.Integer, primary_key=True)
    content = db.Column(db.String(255), nullable=False)
    due_date = db.Column(db.String(20))
    completed = db.Column(db.Boolean, default=False)

    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
