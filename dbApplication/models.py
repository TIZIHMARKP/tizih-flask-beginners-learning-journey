# ============  Models is what we want to be in the database  ============
from app import db

class Person(db.Model):
    __tablename__ = 'people'

    # Defining the fields
    pid = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.Text, nullable=False)
    age = db.Column(db.Integer)
    job = db.Column(db.Text)

    def __repr__(self):
        return f'Person with name {self.name}, job {self.job} and age {self.age}'
    

