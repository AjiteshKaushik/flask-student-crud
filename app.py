from flask import Flask, render_template, url_for, flash, redirect
from datetime import datetime
from flask_sqlalchemy import SQLAlchemy
from forms import registrationform, loginform, posting

app = Flask(__name__)
app.config["SECRET_KEY"] ="f8f9a96b44edad2c37b5e79f5444c61c"
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///student.db'
db = SQLAlchemy(app)

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(20), unique=True, nullable = False)
    email = db.Column(db.String(120), unique=True, nullable = False)   
    image_file = db.Column(db.String(20), nullable = False, default = 'default.jpg')
    password = db.Column(db.String(60), nullable = False)
    posts = db.relationship('Post', backref='author', lazy = True)

    def __repr__(self):
        return f"User('{self.username}', '{self.email}', '{self.image_file}')"
    
class Post(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(20), nullable = False)
    course = db.Column(db.String(120), nullable = False)   
    college = db.Column(db.String(20), nullable = False)
    date_posted = db.Column(db.DateTime, nullable= False, default= datetime.utcnow)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'))

    def __repr__(self):
        return f"Post('{self.id}', '{self.name}', '{self.date_posted}')"


@app.route("/")
@app.route("/home")
def home():
    return render_template("home.html")

@app.route("/get")
def get():
    return render_template("get.html",get=students,title="student info")

@app.route("/get/<int:id>")
def get_id(id):
    for student in students:
        if student["id"]==id:
            return render_template("get_id.html",get=student,title="student info")
    
    return {"error": "not found"},404

@app.route("/delete")
def delete():
    return render_template("delete.html",title="delete page")

@app.route("/post", methods=['GET','POST'])
def post():
    form = posting()
    if form.validate_on_submit():
        flash(f'Student Added','success')
        return redirect("home.html")
    return render_template("post.html", title='student info',form=form)

@app.route("/put")
def put():
    return render_template("put.html",title="Put Page")

@app.route("/register", methods=['GET', 'POST'])
def register():
    form = registrationform()
    if form.validate_on_submit():
        flash(f'account created for {form.username.data}', 'success')
        return redirect(url_for("home"))
    return render_template("registrationform.html", title='register page',form=form)

@app.route("/login", methods=['GET', 'POST'])
def login():
    form = loginform()
    if form.validate_on_submit():
        if form.email.data == 'admin@g.com' and form.password.data == '123' :
            flash(f'you have been logged in', 'success')
            return redirect(url_for('home'))
        else:
            flash(f'incorrect id or password', 'danger')
    return render_template("loginform.html", title='login page',form=form)


if(__name__=="__main__"):
    app.run(debug=True)