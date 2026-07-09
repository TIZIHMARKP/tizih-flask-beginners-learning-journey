# ============  Models is what we want to be in the database  ============
from blueprintApp.app import db
from flask_login import UserMixin


class Person(db.Model):
    __tablename__ = 'people'

    # Defining the fields
    pid = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.Text, nullable=False)
    age = db.Column(db.Integer)
    job = db.Column(db.Text)

    def __repr__(self):
        return f'Person with name {self.name}, job {self.job} and age {self.age}'
    

class User(db.Model, UserMixin):
    __tablename__ = 'users'

    # Defining the fields
    uid = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(150), unique=True, nullable=False)
    password = db.Column(db.String(150), nullable=False)
    role = db.Column(db.String)
    description = db.Column(db.String)

    def __repr__(self):
        return f'<User:  {self.username}, Role: {self.role}'
    
    def get_id(self):
        return str(self.uid)

