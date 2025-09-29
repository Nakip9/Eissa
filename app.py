from flask import Flask, render_template, url_for , redirect, flash, request
from forms import RegistrationForm, Loginform
from flask_sqlalchemy import SQLAlchemy
import sqlite3

app = Flask(__name__)
app.config['SECRET_KEY']="210c03d72f4772678d132cde5f1d826107791f1d317a2189b526fc0d183a2022" 
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///site.db'
app.config["SQL_TRACK_MODIFICATION"] = False
db = SQLAlchemy(app)    
lessons = [{
    'title': 'Request Library Course',
    'course': 'Python',
    'author': 'Ali Abdo',
    'icon': 'les_1.jpg',
    'author_img':'nakip.jpg'
},
{'title': 'Request Library Course',
    'course': 'java',
    'author': 'AboRayan',
    'icon': 'les_2.jpg',
    'author_img':'nakip.jpg'

},
{'title': 'Request Library Course',
    'course': 'SQL',
    'author': 'Abas',
    'icon': 'les_3.jpg', 
    'author_img':'nakip.jpg'

}
]

courses = [
    {
        'name': 'Python',
        'icon': 'python.svg',
        'description': 'Learn Python for automation, web development, and data science.'
    },
    {
        'name': 'Data Analysis',
        'icon': 'analysis.png',
        'description': 'Master techniques to analyze and interpret complex data sets.'
    },
    {
        'name': 'Machine Learning',
        'icon': 'machine-learning.png',
        'description': 'Understand algorithms and models for predictive analytics and AI.'
    },
    {
        'name': 'Web Design',
        'icon': 'web.png',
        'description': 'Explore the fundamentals of creating user-friendly, responsive websites.'
    },
    {
        'name': 'Blockchain',
        'icon': 'blockchain.png',
        'description': 'Grasp the principles of decentralized technology and cryptocurrency.'
    },
    {
        'name': 'Tips & Tricks',
        'icon': 'idea.png',
        'description': 'Get practical insights and shortcuts for improving your tech skills.'
    },
]
class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)    
    fname = db.Column(db.String(25), nullable=False)
    lname = db.Column(db.String(25), nullable=False)
    username = db.Column(db.String(25),unique =  True,  nullable=False)
    email = db.Column(db.String(125), unique = True, nullable = False)
    image_file = db.Column(db.String(20), nullable=False, default="default.jpg")
    password = db.Column(db.String(60), nullable=False)
    def __repr__(self):
        return f"{User.fname} {User.lname} {User.id}"
with app.app_context():
    db.create_all()
@app.route("/")
@app.route("/home")
def home():
    return render_template('home.html', lessons=lessons, courses=courses)

@app.route("/about")
def about():
    return render_template('about.html', title="About")

@app.route("/register", methods= ["GET", "POST"])
def register():
    form = RegistrationForm()
    if form.validate_on_submit():
        flash("you have been signed in successfully")
    if request.method == "POST":
        fname = request.form.get("fname")
        lname = request.form.get("lname")
        password= request.form.get("password")
        store_data(fname, lname)
    return render_template("register.html", form=form)

def store_data(fname, lname):
    conn = sqlite3.connect("users_db.db")
    c = conn.cursor()
    c.execute("CREATE TABLE IF NOT EXISTS data_users(fname TEXT, lname TEXT, username TEXT, password)")
    c.execute("INSERT INTO users (fname, lname) VALUES (?, ?)", (fname, lname))
    conn.commit()
    conn.close()


@app.route("/login", methods = ["GET", "POST"])
def login():
    form = Loginform()
    if form.validate_on_submit():
        if form.email.data == "rayan@gmail.com" and form.password.data == "PASS!!word123":
            flash("you have been logged in ")
            return redirect(url_for("home"))
        else:
            flash("you have entered uncorrect credentials please make sure and try again ")
            return redirect(url_for("login"))
    return render_template("login.html", title="LOGIN", form = form )


@app.route("/resume")
def resume():
    return render_template("resume.html")
if __name__ in "__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True, port=8000)



