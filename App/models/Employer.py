#816026665
#Kendell Ferguson
from App.database import db
from .user import User
# from .InternshipPosition import InternshipPosition 

class Employer(User):
    __tablename__ = 'employer'
    id = db.Column(db.Integer, db.ForeignKey('user.id'), primary_key=True)

    companyName = db.Column(db.String(40), nullable=False)

    # Relationship to InternshipPosition
    positions = db.relationship(
        'InternshipPosition',
        backref='employer',
        lazy=True,
        cascade="all, delete-orphan"
    )

    def __init__(self, email, name, companyName, password):
        super().__init__(username=name, password=password)
        self.companyName = companyName
        self.email = email

    def createInternship(self, title, description):
        newPosition = InternshipPosition(
            title=title,
            description=description,
            employer_id=self.id
        )
        db.session.add(newPosition)
        db.session.commit()
        return newPosition
    
    def evaluate_student(self, shortlist, student, status):
        # Employers can update student status.
        if status not in ['Accepted', 'Rejected', 'Pending']:
            raise ValueError("Status must be 'Accepted', 'Rejected', or 'Pending'") 
        shortlist.update_status(student, status)