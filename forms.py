from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField, BooleanField, IntegerField
from wtforms.validators import DataRequired, Length, Email, EqualTo

class registrationform(FlaskForm):
    username = StringField("Username",validators=[DataRequired(),Length(min=2,max=20)])
    email = StringField("Email",validators=[DataRequired(),Email()]) 
    password = PasswordField("Password",validators=[DataRequired()])
    confirm_password = PasswordField("Confirm Password",validators=[DataRequired(), EqualTo("password")])
    submit = SubmitField("Submit")

class loginform(FlaskForm):
    email = StringField("Email",validators=[DataRequired(),Email()]) 
    password = PasswordField("Password",validators=[DataRequired()])
    remember = BooleanField("remember me")
    submit = SubmitField("login ")

class posting(FlaskForm):
    name = StringField("Name",validators=[DataRequired()])
    id = IntegerField("Student id",validators=[DataRequired()])
    course = StringField("Course",validators=[DataRequired()])
    college = StringField("College",validators=[DataRequired()])
    submit = SubmitField("Post")
