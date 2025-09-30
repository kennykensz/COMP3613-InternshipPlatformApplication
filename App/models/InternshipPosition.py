#816026665
#Kendell Ferguson
from App.database import db

class InternshipPosition(db.Model):
    __tablename__ = "internship_position"
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(40), nullable=False)
    description = db.Column(db.String(256), nullable=False)
    available = db.Column(db.Boolean, default=True)

    #couldnt figure out how to apply user restrictions to different classes
    #creator id is just used to map which 'Employee' created the internshipPositon
    #creator_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=True)

    def __init__(self, title, description, available=True):
        self.title = title
        self.description = description
        self.available = available