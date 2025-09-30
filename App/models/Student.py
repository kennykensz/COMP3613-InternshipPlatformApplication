#816026665
#Kendell Ferguson
from App.database import db
from .user import User

class Student(User):
    __tablename__ = 'student'
    id = db.Column(db.Integer, db.ForeignKey('user.id'), primary_key=True)

    major = db.Column(db.String(20), nullable=False)
    minor = db.Column(db.String(20))
    gpa = db.Column(db.Float, nullable=False)

    def __init__(self,email, major, minor, gpa, username, password):
        super().__init__(username, password)
        self.email = email
        self.major = major
        self.minor = minor
        self.gpa = gpa

    def get_json(self):
        data = super().get_json()  # Get email, username, id from User Class
        data.update({
            'major': self.major,
            'minor': self.minor,
            'gpa': self.gpa
        })
        return data