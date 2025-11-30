from src.models.user import db

class Progress(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=False)
    lesson_id = db.Column(db.Integer, nullable=False) # ID da lição ou módulo
    completion_date = db.Column(db.DateTime, nullable=False, default=db.func.current_timestamp())
    status = db.Column(db.String(50), nullable=False) # e.g., 'completed', 'in_progress'

    user = db.relationship("User", backref=db.backref("progress_entries", lazy=True))

    def __repr__(self):
        return f"<Progress {self.id} for User {self.user_id} - Lesson {self.lesson_id}>"

    def to_dict(self):
        return {
            "id": self.id,
            "user_id": self.user_id,
            "lesson_id": self.lesson_id,
            "completion_date": self.completion_date.isoformat(),
            "status": self.status
        }

