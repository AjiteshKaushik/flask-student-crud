from flask import render_template, url_for, flash, redirect, request
from flaskapp import app, db, bcrypt
from flaskapp.forms import registrationform, loginform, posting
from flaskapp.model import User, Post
from flask_login import login_user, current_user, logout_user, login_required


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
    if current_user.is_authenticated:
        return redirect(url_for('home'))
    form = registrationform()
    if form.validate_on_submit():
        hashed_pass = bcrypt.generate_password_hash(form.password.data).decode('utf-8')
        user = User(username = form.username.data, email = form.email.data, password = hashed_pass)
        with app.app_context():
            db.session.add(user)
            db.session.commit()
        flash(f'account created you can login now', 'success')
        return redirect(url_for("login"))
    return render_template("registrationform.html", title='register page',form=form)

@app.route("/login", methods=['GET', 'POST'])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('home'))
    form = loginform()
    if form.validate_on_submit():
            user = User.query.filter_by(email = form.email.data).first()
            if user and bcrypt.check_password_hash(user.password, form.password.data):
                login_user(user, remember=form.remember.data)
                next_page = request.args.get('next')
                return redirect(next_page) if next_page else redirect(url_for('home'))
            else:
                flash(f'incorrect id or password', 'danger')
    return render_template("loginform.html", title='login page',form=form)

@app.route("/logout")
def logout():
    logout_user()
    return redirect(url_for('home'))

@app.route("/account")
@login_required
def account():
    return render_template("account.html", title='account')