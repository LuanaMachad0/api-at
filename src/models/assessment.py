from src.models.user import db

class Assessment(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=False)
    date = db.Column(db.DateTime, nullable=False, default=db.func.current_timestamp())
    score = db.Column(db.Integer, nullable=False)
    recommendations = db.Column(db.Text, nullable=True)

    user = db.relationship("User", backref=db.backref("assessments", lazy=True))

    def __repr__(self):
        return f"<Assessment {self.id} by User {self.user_id} on {self.date}>"

    def to_dict(self):
        return {
            "id": self.id,
            "user_id": self.user_id,
            "date": self.date.isoformat(),
            "score": self.score,
            "recommendations": self.recommendations
        }

