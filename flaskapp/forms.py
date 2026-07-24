from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField, BooleanField, IntegerField
from wtforms.validators import DataRequired, Length, Email, EqualTo, ValidationError
from flaskapp.model import User

class registrationform(FlaskForm):
    username = StringField("Username",validators=[DataRequired(),Length(min=2,max=20)])
    email = StringField("Email",validators=[DataRequired(),Email()]) 
    password = PasswordField("Password",validators=[DataRequired()])
    confirm_password = PasswordField("Confirm Password",validators=[DataRequired(), EqualTo("password")])
    submit = SubmitField("Submit")

    def validate_username(self,username):
        user = User.query.filter_by(username = username.data).first()
        if user:
            raise ValidationError('username taken')
        
    def validate_email(self,email):
        user = User.query.filter_by(email = email.data).first()
        if user:
            raise ValidationError('email taken')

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
