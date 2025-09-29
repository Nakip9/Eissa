from flask_wtf import FlaskForm
from wtforms import *
from wtforms.validators import DataRequired, Email, Length, regexp, EqualTo
class RegistrationForm(FlaskForm):
    fname = StringField("First name", validators=[DataRequired(), Length(min = 4, max = 25)])
    lname = StringField("lastname",validators=[DataRequired(), Length(min=4, max=25)])
    username = StringField("Username",validators=[DataRequired(), Length(min=4, max=25)])
    email = StringField('email', validators=[DataRequired(), Email()])
    password = PasswordField("password", validators=[DataRequired()])
    confirmPassword = PasswordField("confirmpassword", validators=[DataRequired(),EqualTo("password")])
    submit = SubmitField("signUP")
class Loginform(FlaskForm):
    email = StringField('email', validators=[DataRequired(), Email()])
    password = PasswordField("password", validators=[DataRequired(),regexp("^(?=.*?[A-Z])(?=.*?[a-z])(?=.*?[0-9])(?=.*?[#?!@$%^&*-]).{8,}$") ])
    remember = BooleanField("remember ME")
    submit = SubmitField("signUP")
