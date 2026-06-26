from flask import Flask, render_template, url_for, flash, redirect
from forms import registrationform, loginform, posting
app = Flask(__name__)

app.config["SECRET_KEY"]="f8f9a96b44edad2c37b5e79f5444c61c"

students = [
    {
        "name":"ajitesh",
        "id": 1,
        "course":"cse",
        "college":"jaypee",
        "website":"https://www.jiit.ac.in/"
    },
    {
        "name":"rishi",
        "id": 2,
        "course":"Mtech",
        "college":"thappar",
        "website":"https://admission.thapar.edu/?utm_source=oml&utm_campaign=brand-5-states&gad_source=1&gad_campaignid=23657042815&gbraid=0AAAABC5zL3scz10ZZDuThf9FfQcxMBgOs&gclid=EAIaIQobChMI68--zvX3lAMVFS2DAx1GlTlEEAAYASAAEgL-p_D_BwE"

        
    },
    {
        "name":"vansh",
        "id": 3,
        "course":"ece",
        "college":"muit",
        "website":"https://noida.maharishiuniversity.ac.in/"
    }
]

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
        return redirect(url_for('home'))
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