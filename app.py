from flask import Flask
from flask_sqlalchemy import SQLAlchemy 


app = Flask(__name__)


app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///test.db'


db = SQLAlchemy(app)


class University(db.Model):
    __tablename__ = 'universities'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(50))

    faculties = db.relationship('Faculty', backref='university', cascade="all, delete")


class Faculty(db.Model):
    __tablename__ = 'faculties'
    id = db.Column(db.Integer, primary_key=True)

    name = db.Column(db.String(50))
    university_id = db.Column(db.Integer, db.ForeignKey('universities.id', ondelete='CASCADE'))

    students = db.relationship('Student', backref='faculty', cascade="all, delete")


class Student(db.Model):
    __tablename__ = 'students'
    id = db.Column(db.Integer, primary_key=True)

    name = db.Column(db.String(50))
    faculty_id = db.Column(db.Integer, db.ForeignKey('faculties.id', ondelete='CASCADE'))

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)


menga shunaqa 100 foiz toliq qilib 5 ta masala yozib ber
