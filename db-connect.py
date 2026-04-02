from flask import Flask
from flask_sqlalchemy import SQLAlchemy


app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = (
    'mysql+pymysql://root:1111@localhost/db_name')
db = SQLAlchemy(app)


class User(db.Model):
    __tablename__ = 'users'
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)

    def __repr__(self):
        return '<User %r>' % self.username


with app.app_context():
    db.create_all()


@app.route('/')
def index():
    new_user = User(username='john', email='john@example.com')
    db.session.add(new_user)
    db.session.commit()

    user = User.query.filter_by(username='john').first()

    user.email = 'john@example.com'
    db.session.commit()

    db.session.delete(user)
    db.session.commit()

    return 'CRUD operations completed'
