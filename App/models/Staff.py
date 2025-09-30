#816026665
#Kendell Ferguson
from App.database import db
from .user import User

class Staff(User):
    __tablename__ = 'staff'
    id = db.Column(db.Integer, db.ForeignKey('user.id'), primary_key=True)

    name = db.Column(db.String(20), nullable=False)

    def __init__(self, email, name, password):
        super().__init__(username=name, password=password)
        self.name = name
        self.email = email

    def get_json(self):
        data = super().get_json()  # Gets id, email, username from User
        data.update({
            'name': self.name
        })
        return data