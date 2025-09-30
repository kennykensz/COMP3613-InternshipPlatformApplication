#816026665
#Kendell Ferguson
from App.database import db

class Shortlist(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    #position_id = db.Column(db.Integer, db.ForeignKey('internship_position.id'), nullable=False)
    status = db.Column(db.String(20), default="Pending")  # Pending, Accepted, Rejected

    def __init__(self, student_id, status="Pending"):
        self.student_id = student_id
        self.status = status
