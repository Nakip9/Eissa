from flask import Flask
from flask_sqlalchemy import SQLAlchemy

# Initialize Flask app
app = Flask(__name__)

# Set the database URI
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///site.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False  # Disable modification tracking

# Initialize the database
db = SQLAlchemy(app)

# Define the User model
class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(120), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)

    def __repr__(self):
        return f"User('{self.username}', '{self.email}')"


# Create the tables
with app.app_context():

    db.create_all()

# Insert a new user
@app.route('/add_user')
def add_user():
    new_user = User(username='john_doe', email='john.doe@example.com')
    db.session.add(new_user)
    db.session.commit()
    return f"User {new_user.username} added!"

# Query users
@app.route('/users')
def users():
    users = User.query.all()
    return str(users)

if __name__ == '__main__':
    app.run(debug=True)
